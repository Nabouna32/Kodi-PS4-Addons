# Extensions binaires Kodi pour Orbis

📌 Ce dépôt prépare le catalogue complémentaire de Kodi-PS4. Le dépôt officiel Kodi reste la source des extensions indépendantes de la plateforme. Les bibliothèques génériques sont fournies par PS4-Kit.

## 📦 Canaux

| Canal | Kodi | Plateforme | Publication |
|---|---|---|---|
| [`piers-22`](channels/piers-22/catalogue.md) | 22.0 RC2 | Orbis x86-64 | ⚪ Non qualifiée |

Chaque canal possède un manifeste dans `channels/<canal>/channel.json` : génération Kodi, code de version, API binaire (minimum et version courante), commit Kodi exact et état du chargeur. Les générations ultérieures ont leurs propres chemins ; une rupture d'ABI dans une génération entraîne un canal distinct, jamais un repli vers des binaires incompatibles.

Kodi sélectionne explicitement son canal. Les attributs `minversion`/`maxversion` de `<dir>` dans Kodi sont comparés à **xbmc.addon**, pas au numéro majeur de Kodi ; ils ne suffisent donc pas à isoler Piers. Voir [Kodi #948](https://github.com/Nabouna32/Kodi-PS4/issues/948).

## 📋 Inventaire canonique

[Catalogue Piers 22](channels/piers-22/catalogue.md) : 271 entrées de toutes les plateformes amont, états de portage, versions, recettes et dépendances. Les dix modules déjà portés statiquement sont identifiés, mais ne sont pas encore des binaires installables à la demande. La [grille PS4 de Kodi](https://github.com/Nabouna32/Kodi-PS4/blob/main/docs/suivi-tests-console.md) reste la référence des résultats matériels.

## 🧱 Première vague : dix ports existants

[Manifeste des ports sources](channels/piers-22/ports.json) : versions et SHA-256 des dix sources déjà portées dans Kodi, licence et empreintes des recettes actuelles. Les recettes statiques existantes restent la référence de départ ; elles ne sont pas un format de distribution autonome. Le contrôle réutilise les archives existantes, sans les copier ni les extraire.

```sh
python3 -m scripts.ports check
python3 -m scripts.ports audit-sources --cache /chemin/source-archives --work /chemin/build/piers-rc2
```

Le portage indépendant devra qualifier le format natif et la liaison, puis le chargement autorisé, l’initialisation, l’installation et la mise à jour par Kodi. Aucun binaire n’est annoncé comme téléchargeable avant cette validation.

## 🧪 Validation

```sh
python3 scripts/channels.py check
python3 -m unittest discover -s tests -v
```

Le manifeste initial est dérivé de la source Kodi, sans inventer des versions :

```sh
python3 scripts/channels.py derive ../Kodi-PS4 <commit> piers-22
```

La commande écrit uniquement le JSON sur stdout. Comparer les contrats d'ABI avant d'ajouter un canal ou de changer un manifeste.

## 🔄 Avant de changer de version Kodi

Le schéma 2 de ports.json enregistre l’arbre Git complet des en-têtes publics du dev-kit. La CI vérifie que les deux manifestes désignent le même commit. Le contrôle local suivant compare un commit candidat aux références examinées, sans modifier les fichiers :

```sh
python3 -m scripts.ports audit-kodi ../Kodi-PS4 "$(git -C ../Kodi-PS4 rev-parse HEAD)"
```

La commande vérifie la génération, les 19 contrats d’API, les en-têtes (même à version inchangée), le registre, les dix sources, leurs licences et les fichiers de recette suivis. Une modification déclenche une revue. Une simple avancée de commit à contrat identique passe. Relire le diff des deux commandes de dérivation (`scripts/channels.py derive` et `python3 -m scripts.ports derive`) avant de changer les références ensemble. En cas d’incompatibilité, conserver le canal antérieur et ouvrir un canal distinct.

La construction Orbis du témoin applique ce contrôle au HEAD du checkout fournissant les en-têtes, puis vérifie aussi les trois fichiers réellement utilisés par empreinte. La CI publique ne lit aucun dépôt privé. Un contrôle des sources ne qualifie ni l’ABI du runtime PS4 Kit ni les dépendances transitives ni l’exécution sur PS4.

## 🔎 Audit des archives (hors publication)

```sh
python3 -m scripts.catalog piers-22 /chemin/extension-id-1.0.0.zip
```

Cette commande lit les archives sans les extraire ni les exécuter. Elle contrôle le dossier et le nom du ZIP, les chemins, les collisions, les liens, le CRC, la plateforme, la présence du fichier déclaré par `library_orbis` et les imports ABI du canal. Le rapport JSON contient l'empreinte SHA-256 de chaque archive, ainsi que l'empreinte d'un aperçu déterministe de l'index XML compressé. Il ne génère ni ZIP ni index distribuable et ne qualifie pas le format du binaire, son origine, sa licence ou son exécution.

Le code Kodi actuel sélectionne `library_orbis` et reconnaît `orbis` / `orbis-x86_64`. Son mécanisme repository vérifie le SHA-256 de l'index compressé et des archives (en-tête HTTP ou fichier `.sha256` adjacent). La distribution effective devra conserver ces contrats ; le catalogue du canal reste vide pour le moment.

## 🔐 Contribution et CI

Le dépôt est public, mais la distribution des modules reste fermée. Les changements passent par une PR et la CI GitHub Actions (runner standard) ; la branche `main` est protégée par un ruleset, les fusions sont squash uniquement, et les branches de travail fusionnées sont supprimées. Les contrôles de secrets GitHub sont activés. Les règles de contribution sont dans [AGENTS.md](AGENTS.md).

## 🚧 Publication

Aucun paquet natif téléchargeable n'est actuellement qualifié. Ce dépôt n'est pas encore un dépôt Kodi installable. Le contrôle actuel refuse tout catalogue non vide et tout état de publication active. La qualification ultérieure devra démontrer le chargement autorisé après installation, la mise à jour et la désinstallation, le SDK et les ABI exacts, la compatibilité des dépendances et la licence de chaque paquet.

Les futurs paquets et index seront distribués par canal via HTTPS, avec métadonnées Kodi officielles, empreintes SHA-256 et versions immuables. Pas de binaire de build historisé dans Git, pas de ZIP simulant un module natif, pas de duplication du socle Kodi.

Suivi : [Kodi #948](https://github.com/Nabouna32/Kodi-PS4/issues/948), [cycle des extensions #285](https://github.com/Nabouna32/Kodi-PS4/issues/285), [Kit #573](https://github.com/Nabouna32/PS4-Kit/issues/573).

## 🔬 Décodeur farbfeld de laboratoire

[Source originale GPL-2.0-or-later](lab/farbfeld/decoder.c) et [format farbfeld](https://tools.suckless.org/farbfeld/). Une seule instance, images de 1 à 128 pixels par axe, sortie RGBA ou BGRA. Ce témoin indépendant des dix ports teste les tables C de Piers sans allocation entre runtimes. Les trois en-têtes sont vérifiés par SHA-256 contre [Kodi Piers](https://github.com/xbmc/xbmc/tree/d686683a55d50e576dd282f53fb2bf9914931b38/xbmc/addons/kodi-dev-kit/include/kodi). Une modification de contrat exige une nouvelle qualification.

- 🟢 Hôte Linux avec ASan/UBSan, deux chargements dynamiques, quatre instances, contrôle des pixels, du pas et des refus. CI hôte uniquement.
- 🟢 SDK 368109b et [recette Kit #748](https://github.com/Nabouna32/PS4-Kit/pull/748), bibliothèque PRX autonome, trois exports, archive privée et aperçu d’index contrôlés. Empreintes et preuves dans [#5](https://github.com/Nabouna32/Kodi-PS4-Addons/issues/5).
- 🟡 Le ZIP est destiné aux contrôles locaux. Les licences du CRT et des composants d’empaquetage restent à revoir avant toute redistribution.
- ⚪ Chargement PS4 de ce décodeur, installation et cycle Kodi. 🔴 Le refus historique depuis le stockage utilisateur reste à résoudre. Aucun changement de canal ni ajout à l’inventaire amont.

Depuis la racine, avec SDK, LLVM et OPENORBIS définis selon la recette Kit, et un répertoire de sortie neuf hors du dépôt public :

```sh
export KIT="$(realpath ../ps4-kit)"
export MODULE_INCLUDE="$(realpath ../Kodi-PS4/xbmc/addons/kodi-dev-kit/include)"
bash lab/farbfeld/build.sh
bash lab/farbfeld/build.sh --orbis /tmp/farbfeld-neuf
```

Le mode `--ci` récupère seulement les trois en-têtes publics épinglés dans un répertoire temporaire. Ne publier ni archive ni index avant le test applicatif complet.
