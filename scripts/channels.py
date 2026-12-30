"""Manifestes de qualification des canaux Kodi Orbis (aucune publication)."""
import argparse
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
HEADER = "xbmc/addons/kodi-dev-kit/include/kodi/versions.h"
VERSION = re.compile(r"[0-9]+(?:\.[0-9]+){2}\Z")
CHANNEL = re.compile(r"[a-z][a-z0-9]*-[1-9][0-9]*(?:-abi[1-9][0-9]*)?\Z")
SHA = re.compile(r"[0-9a-f]{40}\Z")


def require(ok, message):
    if not ok:
        raise ValueError(message)


def parse_version(value):
    require(isinstance(value, str) and VERSION.fullmatch(value), "Version ABI invalide")
    return tuple(map(int, value.split(".")))


def derive(version_text, header_text, commit, channel):
    fields = dict(line.split(maxsplit=1) for line in version_text.splitlines()
                  if line.strip() and " " in line)
    defines = dict(re.findall(r'^#define\s+(ADDON_(?:GLOBAL|INSTANCE)_VERSION_\w+)\s+"([^"]+)"',
                              header_text, flags=re.MULTILINE))
    abi = {}
    for key, value in defines.items():
        if key.endswith("_XML_ID"):
            base = key.removesuffix("_XML_ID")
            require(value not in abi, "Identifiant ABI dupliqué")
            abi[value] = {"min": defines[base + "_MIN"], "current": defines[base]}
    manifest = {
        "schema": 1, "channel": channel, "platform": "orbis-x86_64",
        "kodi": {"major": int(fields["VERSION_MAJOR"]), "minor": int(fields["VERSION_MINOR"]),
                 "tag": fields.get("VERSION_TAG", ""), "version_code": fields["VERSION_CODE"],
                 "addon_api": fields["ADDON_API"], "source_commit": commit},
        "binary_abi": abi, "loader": {"state": "unqualified"}, "catalog": [],
    }
    validate(manifest, channel)
    return manifest


def validate(manifest, channel):
    require(set(manifest) == {"schema", "channel", "platform", "kodi", "binary_abi",
                              "loader", "catalog"}, "Champs du manifeste invalides")
    require(manifest["schema"] == 1, "Schéma inconnu")
    require(isinstance(channel, str) and CHANNEL.fullmatch(channel) and
            manifest["channel"] == channel, "Canal invalide")
    require(manifest["platform"] == "orbis-x86_64", "Plateforme incompatible")
    kodi = manifest["kodi"]
    require(set(kodi) == {"major", "minor", "tag", "version_code", "addon_api", "source_commit"},
            "Champs Kodi invalides")
    require(type(kodi["major"]) is int and kodi["major"] == int(channel.split("-")[1]),
            "Génération Kodi incompatible")
    require(type(kodi["minor"]) is int and kodi["minor"] >= 0, "Version mineure invalide")
    require(isinstance(kodi["tag"], str), "Tag Kodi invalide")
    require(isinstance(kodi["source_commit"], str) and SHA.fullmatch(kodi["source_commit"]),
            "Commit Kodi non épinglé")
    parse_version(kodi["version_code"])
    parse_version(kodi["addon_api"])
    abi = manifest["binary_abi"]
    require(isinstance(abi, dict) and "kodi.binary.global.main" in abi and
            any(key.startswith("kodi.binary.instance.") for key in abi), "Contrats ABI absents")
    for key, versions in abi.items():
        require(re.fullmatch(r"kodi\.binary\.(?:global|instance)\.[a-z][a-z0-9]*", key),
                "Identifiant ABI invalide")
        require(set(versions) == {"min", "current"}, "Contrat ABI incomplet")
        require(parse_version(versions["min"]) <= parse_version(versions["current"]),
                "Plage ABI inversée")
    require(manifest["loader"] == {"state": "unqualified"}, "Chargeur non qualifié : publication interdite")
    require(manifest["catalog"] == [], "Catalogue non qualifié : publication interdite")


def git_show(repo, commit, path):
    return subprocess.check_output(["git", "-C", str(repo), "show", f"{commit}:{path}"],
                                   text=True, encoding="utf-8")


def check(root):
    paths = sorted((root / "channels").glob("*/channel.json"))
    require(bool(paths), "Aucun canal trouvé")
    for path in paths:
        validate(json.loads(path.read_text(encoding="utf-8")), path.parent.name)
        print(f"{path.parent.name}: manifeste valide, publication fermée")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("check")
    cmd = sub.add_parser("derive")
    cmd.add_argument("repo", type=Path)
    cmd.add_argument("commit")
    cmd.add_argument("channel")
    args = parser.parse_args()
    try:
        if args.command == "check":
            check(ROOT)
        else:
            require(SHA.fullmatch(args.commit), "Commit complet requis")
            result = derive(git_show(args.repo, args.commit, "version.txt"),
                            git_show(args.repo, args.commit, HEADER), args.commit, args.channel)
            print(json.dumps(result, indent=2, sort_keys=True))
    except (ValueError, KeyError, TypeError, OSError, subprocess.CalledProcessError) as error:
        print(f"Erreur : {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
