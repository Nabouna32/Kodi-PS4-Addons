import copy
import json
from pathlib import Path
import unittest

from scripts.channels import derive, validate

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = json.loads((ROOT / "channels/piers-22/channel.json").read_text(encoding="utf-8"))


class ChannelTests(unittest.TestCase):
    def test_piers(self):
        validate(MANIFEST, "piers-22")

    def test_future_generation(self):
        old = copy.deepcopy(MANIFEST)
        old["channel"] = "future-23"
        old["kodi"]["major"] = 23
        validate(old, "future-23")
        self.assertNotEqual(old["channel"], MANIFEST["channel"])

    def test_incompatible_generation(self):
        with self.assertRaises(ValueError):
            validate(MANIFEST, "piers-23")

    def test_platform(self):
        modified = dict(MANIFEST, platform="linux-x86_64")
        with self.assertRaises(ValueError):
            validate(modified, "piers-22")

    def test_unqualified_catalog(self):
        with self.assertRaises(ValueError):
            validate(dict(MANIFEST, catalog=[{"id": "test.addon"}]), "piers-22")

    def test_unqualified_loader(self):
        with self.assertRaises(ValueError):
            validate(dict(MANIFEST, loader={"state": "qualified"}), "piers-22")

    def test_inverted_abi(self):
        modified = copy.deepcopy(MANIFEST)
        modified["binary_abi"]["kodi.binary.global.main"]["min"] = "99.0.0"
        with self.assertRaises(ValueError):
            validate(modified, "piers-22")

    def test_missing_abi(self):
        with self.assertRaises(ValueError):
            validate(dict(MANIFEST, binary_abi={}), "piers-22")

    def test_derive_from_source(self):
        version = "VERSION_MAJOR 22\nVERSION_MINOR 0\nVERSION_TAG RC2\nVERSION_CODE 21.90.902\nADDON_API 21.90.902\n"
        header = """#define ADDON_GLOBAL_VERSION_MAIN "2.0.4"
#define ADDON_GLOBAL_VERSION_MAIN_MIN "2.0.3"
#define ADDON_GLOBAL_VERSION_MAIN_XML_ID "kodi.binary.global.main"
#define ADDON_INSTANCE_VERSION_PVR "9.2.0"
#define ADDON_INSTANCE_VERSION_PVR_MIN "9.2.0"
#define ADDON_INSTANCE_VERSION_PVR_XML_ID "kodi.binary.instance.pvr"
"""
        manifest = derive(version, header, "a" * 40, "piers-22")
        self.assertEqual(manifest["binary_abi"]["kodi.binary.global.main"]["min"], "2.0.3")
        self.assertEqual(manifest["catalog"], [])


if __name__ == "__main__":
    unittest.main()
