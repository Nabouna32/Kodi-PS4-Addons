"""Préparer les dix ports sources existants, sans créer de faux paquets natifs."""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys
import tarfile

from . import channels
from .channels import ROOT, SHA, require

PORTS = {
    "inputstream.adaptive": ("adaptive", "xbmc/inputstream.adaptive", "work",
                             "adaptive/isa-{commit}.tar.gz"),
    "inputstream.ffmpegdirect": ("ffmpegdirect", "xbmc/inputstream.ffmpegdirect", "work",
                                 "ffmpegdirect/inputstream.ffmpegdirect.tar.gz"),
    "inputstream.rtmp": ("rtmp", "xbmc/inputstream.rtmp", "cache", "inputstream.rtmp-{version}.tar.gz"),
    "pvr.hts": ("htsp", "kodi-pvr/pvr.hts", "cache", "pvr.hts-{commit}.tar.gz"),
    "pvr.iptvsimple": ("iptvsimple", "kodi-pvr/pvr.iptvsimple", "cache", "pvr.iptvsimple-{version}.tar.gz"),
    "pvr.vuplus": ("vuplus", "kodi-pvr/pvr.vuplus", "cache", "pvr.vuplus-{commit}.tar.gz"),
    "vfs.libarchive": ("archive-vfs", "xbmc/vfs.libarchive", "work", "archive-vfs/vfs.libarchive.tar.gz"),
    "vfs.smb2": ("smb2", "xbmc/vfs.smb2", "work", "smb2/vfs.smb2.tar.gz"),
    "imagedecoder.raw": ("raw", "xbmc/imagedecoder.raw", "cache", "imagedecoder.raw-{commit}.tar.gz"),
    "visualization.spectrum": ("spectrum", "xbmc/visualization.spectrum", "cache",
                               "visualization.spectrum-{commit}.tar.gz"),
}
HEX64 = re.compile(r"[0-9a-f]{64}\Z")
MAX_ARCHIVE = 100 * 1024 * 1024
MAX_LICENSE = 512 * 1024


def git(repo, *args):
    return subprocess.check_output(["git", "-C", str(repo), *args])


def derive(repo, commit):
    require(SHA.fullmatch(commit), "Commit Kodi complet requis")
    registry = git(repo, "show", f"{commit}:xbmc/addons/binary-addons/AddonDll.cpp").decode()
    ids = set(re.findall(r'\{"([a-z0-9_.-]+)",\s+ADDON::AddonType::', registry))
    require(ids == set(PORTS), "Le registre statique diffère de la première vague")
    ports = {}
    for addon_id, (directory, upstream_repo, origin, hint) in sorted(PORTS.items()):
        root = f"toolchain/{directory}"
        lock_path = f"{root}/{'upstream.lock.json' if directory == 'adaptive' else 'lock.json'}"
        lock = json.loads(git(repo, "show", f"{commit}:{lock_path}"))
        upstream = lock.get("upstream", lock.get("addon", lock))
        version = upstream["version"]
        revision = upstream.get("commit", upstream.get("upstream_commit"))
        digest = upstream.get("sha256", upstream.get("archive_sha256"))
        expected_url = f"https://codeload.github.com/{upstream_repo}/tar.gz/{revision}"
        require(upstream.get("url", expected_url) == expected_url, f"Source inattendue : {addon_id}")
        paths = git(repo, "ls-tree", "-r", "--name-only", commit, root).decode().splitlines()
        recipe_paths = sorted(p for p in paths if p.endswith(".patch") or
                              p.endswith("/CMakeLists.txt") or p == lock_path)
        recipe_paths += [f"toolchain/scripts/build-piers-{directory}.sh",
                         f"toolchain/scripts/stage-{directory}.py"]
        recipe = {p: hashlib.sha256(git(repo, "show", f"{commit}:{p}")).hexdigest()
                  for p in recipe_paths}
        ports[addon_id] = {
            "version": version, "source_commit": revision, "source_url": expected_url,
            "source_sha256": digest, "license_sha256": upstream["license_sha256"],
            "license_declared": upstream.get("license"),
            "source_cache_hint": {"root": origin, "path": hint.format(commit=revision, version=version)},
            "recipe_files": recipe, "state": "source-port-static",
        }
    devkit = git(repo, "rev-parse", f"{commit}:xbmc/addons/kodi-dev-kit/include/kodi").decode().strip()
    manifest = {"schema": 2, "devkit_tree": devkit, "channel": "piers-22", "kodi_commit": commit,
                "standalone_loader": "unqualified", "ports": ports}
    validate(manifest)
    return manifest


def validate(manifest):
    require(manifest["schema"] == 2 and manifest["channel"] == "piers-22", "Canal inconnu")
    require(SHA.fullmatch(manifest["devkit_tree"]), "Arbre du dev-kit invalide")
    require(SHA.fullmatch(manifest["kodi_commit"]), "Référence Kodi invalide")
    require(manifest["standalone_loader"] == "unqualified", "Chargeur non qualifié")
    require(set(manifest["ports"]) == set(PORTS), "Les dix ports initiaux doivent être présents")
    for addon_id, entry in manifest["ports"].items():
        directory, upstream_repo, origin, hint = PORTS[addon_id]
        require(entry["state"] == "source-port-static", "Statut de publication interdit")
        require(re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", entry["version"]), "Version invalide")
        revision = entry["source_commit"]
        require(SHA.fullmatch(revision), "Commit source invalide")
        require(entry["source_url"] == f"https://codeload.github.com/{upstream_repo}/tar.gz/{revision}",
                "URL source non conforme")
        require(all(HEX64.fullmatch(entry[k]) for k in ("source_sha256", "license_sha256")),
                "Empreinte invalide")
        require(entry["source_cache_hint"] == {
            "root": origin, "path": hint.format(commit=revision, version=entry["version"])},
            "Chemin cache inattendu")
        files = entry["recipe_files"]
        require(f"toolchain/scripts/build-piers-{directory}.sh" in files and
                f"toolchain/scripts/stage-{directory}.py" in files and
                f"toolchain/{directory}/CMakeLists.txt" in files, "Recette incomplète")
        require(all(HEX64.fullmatch(digest) for digest in files.values()), "Empreintes recette invalides")


def check_pair(channel, ports):
    channels.validate(channel, "piers-22")
    validate(ports)
    require(channel["kodi"]["source_commit"] == ports["kodi_commit"],
            "Les manifestes ne ciblent pas le même commit Kodi")


def compare(channel, ports, candidate, recipes):
    check_pair(channel, ports)
    check_pair(candidate, recipes)
    # A new commit alone does not invalidate the reviewed contract.
    differences = []
    if channel["binary_abi"] != candidate["binary_abi"]:
        differences.append("versions ABI")
    if dict(channel["kodi"], source_commit=None) != dict(candidate["kodi"], source_commit=None):
        differences.append("version Kodi")
    if ports["devkit_tree"] != recipes["devkit_tree"]:
        differences.append("en-têtes du dev-kit")
    for name in sorted(PORTS):
        before, after = ports["ports"][name], recipes["ports"][name]
        for field in sorted(before.keys() | after.keys()):
            if field not in before or field not in after or before[field] != after[field]:
                differences.append(f"{name}/{field}")
    require(not differences, "Revue requise avant utilisation : " + ", ".join(differences))


def audit_kodi(repo, commit, channel, ports):
    recipes = derive(repo, commit)
    candidate = channels.derive(channels.git_show(repo, commit, "version.txt"),
                                channels.git_show(repo, commit, channels.HEADER),
                                commit, "piers-22")
    compare(channel, ports, candidate, recipes)


def audit_archive(path, entry):
    require(path.is_file() and path.stat().st_size <= MAX_ARCHIVE, "Archive absente ou trop volumineuse")
    with path.open("rb") as stream:
        require(hashlib.file_digest(stream, "sha256").hexdigest() == entry["source_sha256"],
                "Empreinte source différente")
        stream.seek(0)
        with tarfile.open(fileobj=stream, mode="r:gz") as archive:
            licenses = []
            for member in archive:
                posix = PurePosixPath(member.name)
                if len(posix.parts) == 2 and posix.name == "LICENSE.md":
                    require(member.isfile() and member.size <= MAX_LICENSE, "Licence invalide")
                    licenses.append(archive.extractfile(member).read())
            require(len(licenses) == 1, "Licence amont absente ou ambiguë")
            require(hashlib.sha256(licenses[0]).hexdigest() == entry["license_sha256"],
                    "Empreinte licence différente")


def check_archives(manifest, cache, work):
    validate(manifest)
    for addon_id, entry in manifest["ports"].items():
        hint = entry["source_cache_hint"]
        root = cache if hint["root"] == "cache" else work
        path = root / hint["path"]
        try:
            audit_archive(path, entry)
        except (ValueError, OSError, tarfile.TarError) as error:
            raise ValueError(f"{addon_id}: {error}") from error
        print(f"{addon_id} {entry['version']}: archive et licence vérifiées (source uniquement)")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    derive_cmd = sub.add_parser("derive")
    derive_cmd.add_argument("repo", type=Path)
    derive_cmd.add_argument("commit")
    sub.add_parser("check")
    kodi = sub.add_parser("audit-kodi")
    kodi.add_argument("repo", type=Path)
    kodi.add_argument("commit")
    audit = sub.add_parser("audit-sources")
    audit.add_argument("--cache", required=True, type=Path)
    audit.add_argument("--work", required=True, type=Path)
    args = parser.parse_args()
    try:
        if args.command == "derive":
            print(json.dumps(derive(args.repo, args.commit), indent=2, sort_keys=True))
        else:
            manifest = json.loads((ROOT / "channels/piers-22/ports.json").read_text(encoding="utf-8"))
            channel = json.loads((ROOT / "channels/piers-22/channel.json").read_text(encoding="utf-8"))
            check_pair(channel, manifest)
            if args.command == "audit-kodi":
                audit_kodi(args.repo, args.commit, channel, manifest)
                print(f"{args.commit} : versions, dev-kit et dix recettes identiques, hors exécution")
            elif args.command == "audit-sources":
                check_archives(manifest, args.cache, args.work)
            else:
                print("10 sources épinglées ; aucun module autonome qualifié")
    except (ValueError, KeyError, TypeError, OSError, tarfile.TarError, subprocess.CalledProcessError) as error:
        print(f"Erreur : {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
