import copy
import json
import unittest

from scripts.ports import ROOT, compare


class ContractTest(unittest.TestCase):
    def setUp(self):
        folder = ROOT / "channels/piers-22"
        self.channel = json.loads((folder / "channel.json").read_text())
        self.ports = json.loads((folder / "ports.json").read_text())
        self.next = copy.deepcopy(self.channel)
        self.recipes = copy.deepcopy(self.ports)
        self.next["kodi"]["source_commit"] = self.recipes["kodi_commit"] = "1" * 40

    def audit(self):
        compare(self.channel, self.ports, self.next, self.recipes)

    def test_unrelated_commit(self):
        self.audit()

    def test_mixed_revisions(self):
        self.recipes["kodi_commit"] = "2" * 40
        with self.assertRaisesRegex(ValueError, "même commit"):
            self.audit()

    def test_abi(self):
        self.next["binary_abi"]["kodi.binary.global.main"]["current"] = "2.0.5"
        with self.assertRaisesRegex(ValueError, "versions ABI"):
            self.audit()

    def test_header_without_version_change(self):
        self.recipes["devkit_tree"] = "3" * 40
        with self.assertRaisesRegex(ValueError, "dev-kit"):
            self.audit()

    def test_recipe_source_and_license(self):
        raw = self.recipes["ports"]["imagedecoder.raw"]
        raw["recipe_files"]["toolchain/raw/lock.json"] = "4" * 64
        raw["license_sha256"] = "5" * 64
        raw["source_sha256"] = "6" * 64
        with self.assertRaisesRegex(ValueError, "license_sha256.*recipe_files.*source_sha256"):
            self.audit()
