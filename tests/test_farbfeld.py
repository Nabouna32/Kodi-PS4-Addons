"""Keep the laboratory decoder separate from the published catalogue."""
import json
import unittest
from xml.etree import ElementTree as ET

from scripts.channels import ROOT


class FarbfeldTest(unittest.TestCase):
    def test_piers_contract(self):
        channel = json.loads((ROOT / "channels/piers-22/channel.json").read_text())
        addon = ET.parse(ROOT / "lab/farbfeld/addon.xml").getroot()
        self.assertEqual(addon.get("id"), "imagedecoder.farbfeld")
        self.assertEqual(addon.find("extension[@point='kodi.imagedecoder']").get("library_orbis"),
                         "libFarbfeld.prx")
        metadata = addon.find("extension[@point='xbmc.addon.metadata']")
        self.assertEqual(metadata.findtext("platform"), channel["platform"])
        self.assertEqual(metadata.findtext("license"), "GPL-2.0-or-later")
        imports = addon.findall("./requires/import")
        self.assertEqual(len(imports), 2)
        keys = {"kodi.binary.global.main", "kodi.binary.instance.imagedecoder"}
        self.assertEqual({element.get("addon") for element in imports}, keys)
        for element in imports:
            self.assertEqual(channel["binary_abi"][element.get("addon")],
                             {"min": element.get("minversion"), "current": element.get("version")})
