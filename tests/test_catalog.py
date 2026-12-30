import copy
import hashlib
import json
from pathlib import Path
import stat
import tempfile
import unittest
import zipfile

from scripts import channels
from scripts.catalog import audit, preview

MANIFEST = json.loads((channels.ROOT / "channels/piers-22/channel.json").read_text())
XML = """<addon id="test.metadata" version="1.0.0" name="Test metadata">
<requires>
<import addon="kodi.binary.global.main" version="2.0.4"/>
<import addon="kodi.binary.instance.pvr" version="9.2.0"/>
</requires>
<extension point="kodi.pvrclient" library_orbis="metadata-only"/>
<extension point="xbmc.addon.metadata"><platform>orbis-x86_64</platform></extension>
</addon>"""


class CatalogTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)

    def package(self, xml=XML, *, filename="test.metadata-1.0.0.zip", library=True, extra=None):
        path = self.root / filename
        with zipfile.ZipFile(path, "w") as archive:
            archive.writestr("test.metadata/addon.xml", xml)
            if library:
                # Témoin inerte : aucun code natif ni prétendue qualification.
                archive.writestr("test.metadata/metadata-only", b"non-executable fixture")
            if extra:
                archive.writestr(*extra)
        return path

    def test_metadata_only(self):
        path = self.package()
        report, _ = audit(path, MANIFEST)
        self.assertEqual(report["state"], "metadata-only")
        self.assertEqual(report["sha256"], hashlib.sha256(path.read_bytes()).hexdigest())

    def test_deterministic_preview(self):
        path = self.package()
        first = preview([path], MANIFEST)
        self.assertEqual(first, preview([path], MANIFEST))
        self.assertEqual(first["state"], "preview-not-published")

    def test_duplicate_version(self):
        path = self.package()
        with self.assertRaises(ValueError):
            preview([path, path], MANIFEST)

    def test_wrong_platform(self):
        with self.assertRaises(ValueError):
            audit(self.package(XML.replace("orbis-x86_64", "linux")), MANIFEST)

    def test_wrong_abi(self):
        with self.assertRaises(ValueError):
            audit(self.package(XML.replace("9.2.0", "9.3.0")), MANIFEST)

    def test_unknown_abi(self):
        with self.assertRaises(ValueError):
            audit(self.package(XML.replace("instance.pvr", "instance.unknown")), MANIFEST)

    def test_other_channel_abi(self):
        future = copy.deepcopy(MANIFEST)
        future["channel"] = "future-23"
        future["kodi"]["major"] = 23
        future["binary_abi"]["kodi.binary.instance.pvr"] = {"min": "10.0.0", "current": "10.0.0"}
        with self.assertRaises(ValueError):
            audit(self.package(), future)

    def test_missing_library(self):
        with self.assertRaises(ValueError):
            audit(self.package(library=False), MANIFEST)

    def test_wrong_filename(self):
        with self.assertRaises(ValueError):
            audit(self.package(filename="wrong.zip"), MANIFEST)

    def test_traversal(self):
        with self.assertRaises(ValueError):
            audit(self.package(extra=("test.metadata/../outside", b"x")), MANIFEST)

    def test_symlink(self):
        link = zipfile.ZipInfo("test.metadata/link")
        link.create_system = 3
        link.external_attr = (stat.S_IFLNK | 0o777) << 16
        with self.assertRaises(ValueError):
            audit(self.package(extra=(link, b"outside")), MANIFEST)

    def test_case_collision(self):
        with self.assertRaises(ValueError):
            audit(self.package(extra=("test.metadata/ADDON.XML", b"x")), MANIFEST)

    def test_non_utf8_xml(self):
        with self.assertRaises(ValueError):
            audit(self.package(XML.encode("utf-16")), MANIFEST)

    def test_xml_entity(self):
        with self.assertRaises(ValueError):
            audit(self.package("<!DOCTYPE addon [<!ENTITY x 'test'>]>" + XML), MANIFEST)


if __name__ == "__main__":
    unittest.main()
