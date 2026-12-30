import copy
import hashlib
import io
import json
from pathlib import Path
import tarfile
import tempfile
import unittest

from scripts.ports import ROOT, audit_archive, validate

MANIFEST = json.loads((ROOT / "channels/piers-22/ports.json").read_text(encoding="utf-8"))


class PortTests(unittest.TestCase):
    def test_ten_sources(self):
        validate(MANIFEST)
        self.assertEqual(len(MANIFEST["ports"]), 10)

    def test_no_published_claim(self):
        altered = copy.deepcopy(MANIFEST)
        altered["ports"]["vfs.smb2"]["state"] = "published"
        with self.assertRaises(ValueError):
            validate(altered)

    def test_source_url(self):
        altered = copy.deepcopy(MANIFEST)
        altered["ports"]["vfs.smb2"]["source_url"] = "https://example.org/archive"
        with self.assertRaises(ValueError):
            validate(altered)

    def test_source_archive(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "fixture.tar.gz"
            license_content = b"test license fixture"
            with tarfile.open(path, "w:gz") as archive:
                info = tarfile.TarInfo("test/LICENSE.md")
                info.size = len(license_content)
                archive.addfile(info, io.BytesIO(license_content))
            entry = {"source_sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
                     "license_sha256": hashlib.sha256(license_content).hexdigest()}
            audit_archive(path, entry)
            with self.assertRaises(ValueError):
                audit_archive(path, dict(entry, source_sha256="0" * 64))
            with self.assertRaises(ValueError):
                audit_archive(path, dict(entry, license_sha256="0" * 64))


if __name__ == "__main__":
    unittest.main()
