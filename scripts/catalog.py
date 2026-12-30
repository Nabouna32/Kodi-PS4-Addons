"""Audit hors publication des archives d'extensions Orbis et aperçu d'index."""
import argparse
import gzip
import hashlib
import json
import io
import os
from pathlib import Path, PurePosixPath
import re
import stat
import sys
import xml.etree.ElementTree as ET
import zipfile

from .channels import ROOT, parse_version, require, validate

MAX_ARCHIVE = 256 * 1024 * 1024
MAX_EXPANDED = 512 * 1024 * 1024
MAX_XML = 512 * 1024
MAX_MEMBERS = 10000
ADDON_ID = re.compile(r"[a-z0-9][a-z0-9_.-]*\Z")
ADDON_VERSION = re.compile(r"[0-9]+(?:\.[0-9]+){1,3}(?:[-+~][A-Za-z0-9._-]+)?\Z")


def member_name(info):
    name = info.filename
    path = PurePosixPath(name)
    require(name and not path.is_absolute() and "\\" not in name and ":" not in name and
            not any(ord(c) < 32 for c in name) and
            all(part not in ("", ".", "..") for part in name.rstrip("/").split("/")),
            f"Chemin ZIP invalide : {name!r}")
    mode = stat.S_IFMT(info.external_attr >> 16)
    require(mode in (0, stat.S_IFREG, stat.S_IFDIR), f"Entrée ZIP non régulière : {name}")
    require(not info.flag_bits & 1, "Archive chiffrée non prise en charge")
    return name.rstrip("/")


def audit(path, channel):
    require(path.is_file(), "Archive absente")
    with path.open("rb") as stream:
        initial = os.fstat(stream.fileno())
        require(initial.st_size <= MAX_ARCHIVE, "Archive trop volumineuse")
        digest = hashlib.file_digest(stream, "sha256").hexdigest()
        stream.seek(0)
        with zipfile.ZipFile(stream) as archive:
            members = archive.infolist()
            require(0 < len(members) <= MAX_MEMBERS, "Nombre d'entrées ZIP invalide")
            require(sum(item.file_size for item in members) <= MAX_EXPANDED, "Archive décompressée trop volumineuse")
            files = {}
            seen = set()
            for item in members:
                name = member_name(item)
                folded = name.casefold()
                require(folded not in seen, f"Entrée ZIP dupliquée : {name}")
                seen.add(folded)
                if not item.is_dir():
                    files[name] = item
            roots = {name.split("/")[0] for name in seen}
            require(len(roots) == 1, "L'archive doit contenir un unique dossier d'extension")
            descriptors = [name for name in files if name.count("/") == 1 and name.endswith("/addon.xml")]
            require(len(descriptors) == 1, "addon.xml absent ou ambigu")
            descriptor = descriptors[0]
            require(files[descriptor].file_size <= MAX_XML, "addon.xml trop volumineux")
            raw = archive.read(descriptor).decode("utf-8-sig")
            require("\x00" not in raw, "addon.xml doit être en UTF-8")
            require("<!DOCTYPE" not in raw.upper() and "<!ENTITY" not in raw.upper(),
                    "Déclarations XML externes interdites")
            addon = ET.fromstring(raw)
            require(addon.tag == "addon", "Racine XML invalide")
            addon_id = addon.get("id", "")
            version = addon.get("version", "")
            require(ADDON_ID.fullmatch(addon_id) and ADDON_VERSION.fullmatch(version),
                    "Identifiant ou version d'extension invalide")
            require(descriptor == f"{addon_id}/addon.xml", "Le dossier ne correspond pas à l'identifiant")
            require(path.name == f"{addon_id}-{version}.zip", "Le nom du ZIP ne correspond pas à addon.xml")
            metadata = addon.findall("./extension[@point='xbmc.addon.metadata']")
            require(len(metadata) == 1, "Métadonnées d'extension absentes ou ambiguës")
            platforms = (metadata[0].findtext("platform") or "").split()
            require(platforms and set(platforms) <= {"orbis", "orbis-x86_64"},
                    "Plateforme Orbis explicite requise")
            libraries = set()
            for element in addon.findall("extension"):
                library = element.get("library_orbis")
                if library is not None:
                    require(library and "/" not in library and "\\" not in library and
                            ":" not in library and library not in (".", ".."),
                            "Nom de bibliothèque Orbis invalide")
                    entry = f"{addon_id}/{library}"
                    require(entry in files and files[entry].file_size > 0,
                            f"Bibliothèque Orbis absente ou vide : {library}")
                    libraries.add(library)
            require(bool(libraries), "Aucune bibliothèque Orbis déclarée")
            imports = {}
            for element in addon.findall("./requires/import"):
                key = element.get("addon", "")
                if not key.startswith("kodi.binary."):
                    continue
                require(key not in imports, "Import ABI dupliqué")
                require(key in channel["binary_abi"], f"ABI inconnue : {key}")
                requested = element.get("version", "")
                contract = channel["binary_abi"][key]
                require(parse_version(contract["min"]) <= parse_version(requested) <=
                        parse_version(contract["current"]), f"ABI incompatible : {key} {requested}")
                imports[key] = requested
            require("kodi.binary.global.main" in imports and
                    any(key.startswith("kodi.binary.instance.") for key in imports),
                    "Imports ABI globaux et d'instance requis")
            require(archive.testzip() is None, "CRC ZIP invalide")
        final = os.fstat(stream.fileno())
        require((initial.st_size, initial.st_mtime_ns, initial.st_ctime_ns) ==
                (final.st_size, final.st_mtime_ns, final.st_ctime_ns), "Archive modifiée pendant l audit")
    report = {"id": addon_id, "version": version, "channel": channel["channel"],
              "sha256": digest, "size": initial.st_size, "libraries": sorted(libraries),
              "abi_imports": imports, "state": "metadata-only"}
    return report, addon


def preview(paths, channel):
    entries = [audit(path, channel) for path in paths]
    entries.sort(key=lambda entry: (entry[0]["id"], entry[0]["version"]))
    identities = [(report["id"], report["version"]) for report, _ in entries]
    require(len(identities) == len(set(identities)), "Extension/version dupliquée")
    index = ET.Element("addons")
    for _, addon in entries:
        index.append(addon)
    body = ET.tostring(index, encoding="utf-8", xml_declaration=True)
    output = io.BytesIO()
    with gzip.GzipFile(filename="", mode="wb", fileobj=output, mtime=0) as zipped:
        zipped.write(body)
    compressed = output.getvalue()
    return {
        "channel": channel["channel"], "state": "preview-not-published",
        "packages": [entry[0] for entry in entries],
        "index_preview": {"xml_sha256": hashlib.sha256(body).hexdigest(),
                          "gzip_sha256": hashlib.sha256(compressed).hexdigest(),
                          "gzip_size": len(compressed)},
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("channel")
    parser.add_argument("packages", nargs="+", type=Path)
    args = parser.parse_args()
    try:
        # Aucun accès hors de l'arborescence des canaux.
        require(re.fullmatch(r"[a-z][a-z0-9]*-[1-9][0-9]*(?:-abi[1-9][0-9]*)?", args.channel),
                "Canal invalide")
        manifest = ROOT / "channels" / args.channel / "channel.json"
        channel = json.loads(manifest.read_text(encoding="utf-8"))
        validate(channel, args.channel)
        print(json.dumps(preview(args.packages, channel), indent=2, sort_keys=True))
    except (ValueError, KeyError, TypeError, OSError, ET.ParseError, zipfile.BadZipFile,
            RuntimeError, NotImplementedError) as error:
        print(f"Erreur : {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
