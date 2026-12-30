# 🧩 Catalogue des extensions binaires Kodi Piers (22) · Orbis

> Version : 1.5 | Dernière mise à jour : 2026-12-30 01:34 (Europe/Paris)

[Accueil](../../README.md) · [Contrat du canal](channel.json) · [État du cœur Kodi](https://github.com/Nabouna32/Kodi-PS4/blob/main/docs/capacites-kodi.md) · [Essais PS4](https://github.com/Nabouna32/Kodi-PS4/blob/main/docs/suivi-tests-console.md)

## 📌 Périmètre et provenance

Les extensions binaires sont des modules optionnels indépendants du moteur Kodi. L'objectif couvre **toutes les plateformes amont**, et non uniquement Linux ou FreeBSD : un ID est compté une seule fois quel que soit le nombre de variantes. Les sources portables sont recompilées et adaptées pour Orbis x86-64 ; les binaires Linux, FreeBSD, Windows ou Android ne sont pas directement compatibles. Une extension propre à une API de plateforme doit être étudiée, et refusée uniquement sur preuve d'incompatibilité ou de licence.

La cible est le dépôt Orbis additionnel, avec installation à la demande. **Les 10 modules déjà intégrés sont liés statiquement à Kodi, pas des archives autonomes installables.** Ce catalogue ne distribue donc aucun ZIP natif à ce jour. La première vague de portage séparé reprendra ces dix modules après qualification du chargeur autorisé ([Kit #573](https://github.com/Nabouna32/PS4-Kit/issues/573), [Kodi #948](https://github.com/Nabouna32/Kodi-PS4/issues/948)). Leurs sources, preuves et adaptations actuelles restent dans [Kodi-PS4](https://github.com/Nabouna32/Kodi-PS4/blob/main/docs/extensions-binaires.md#-contrat-et-preuves-des-modules-intégrés).

Inventaire transféré depuis Kodi-PS4 au commit [`163ee9ce`](https://github.com/Nabouna32/Kodi-PS4/tree/163ee9ce861e2f8201892a54d436d71473fb6450) ; aucune nouvelle collecte amont effectuée lors du transfert.

Deux sources officielles, complémentaires et distinctes, consultées en lecture seule :

- [Catalogue distribué Piers](https://mirrors.kodi.tv/addons/piers/addons.xml.gz), [checksum SHA-256 officiel](https://mirrors.kodi.tv/addons/piers/addons.xml.gz?sha256) comparé à l’empreinte `1825c9c76fd103510f2bbf1d5aeb0efdfc92c54dd39ca419104912e24289023b`. Métadonnées XML uniquement : 1 996 110 octets compressés, 20 465 625 décodés, 2545 déclarations, 1161 IDs tous types. Ce checksum est une vérification d’intégrité, pas une signature ni une licence.
- [Catalogue officiel des recettes de compilation Piers](https://api.github.com/repos/xbmc/repo-binary-addons/git/trees/1eef162b704c203543125fd458984ecde9d0a253?recursive=1) (arbre Git exact `1eef162b704c203543125fd458984ecde9d0a253`, 278 entrées, non tronqué ; 92 recettes texte `ID/ID.txt` récupérées). Utilisé par [le bootstrap Kodi](https://github.com/Nabouna32/Kodi-PS4/blob/main/cmake/addons/bootstrap/repositories/binary-addons.txt). Chaque lien de recette ci-dessous pointe vers le blob immutable de cet arbre ; le lien de source et sa référence sont ceux effectivement déclarés, pas une révision déjà qualifiée Orbis.

Méthode : sélectionner dans chaque déclaration XML une extension dont un attribut `library` ou `library_*` désigne une bibliothèque native (.so, .dll, .dylib, .oelf, .prx, .sprx), dédupliquer par ID et conserver toutes les versions déclarées. Ne pas traiter un économiseur .py comme binaire simplement du fait de son point d’extension. Le HTML officiel du miroir recoupe les variantes du catalogue. Aucune variante Orbis dans l’index. Aucun addon, média ou archive de code téléchargé pour cet inventaire.

| Périmètre | Nombre |
|---|---:|
| IDs binaires réellement distribués (1 652 variantes) | 268 |
| Recettes du catalogue de compilation | 92 |
| Recoupement des deux catalogues | 89 |
| Entrées brutes de l’union (dont un agrégateur) | 271 |
| Modules statiquement intégrés Orbis | 10 (9 distribués, SMB2 recette seulement) |
| IDs distribués non portés au port Orbis | 259 |
| Paquets natifs Orbis installables et publiés | 0 |

La famille jeux représente 159 IDs (157 cores Libretro, l’adaptateur `game.libretro` et les presets shader) et ne doit pas être confondue avec RetroPlayer, moteur intégré à Kodi. Le reste comprend des décodeurs, encodeurs, flux, PVR, VFS, visualisations, périphériques et économiseurs. Les douze économiseurs script suivants sont exclus du décompte natif : `screensaver.atv4`, `screensaver.bing`, `screensaver.digitalclock`, `screensaver.google.earth`, `screensaver.kaster`, `screensaver.picture.slideshow`, `screensaver.splitflap`, `screensaver.turnoff`, `screensaver.unsplash`, `screensaver.videosaver`, `screensaver.weather`, `script.plexmod`.

## 🚦 Statuts de suivi

Deux dimensions distinctes : le portage logiciel et la validation réelle.

| Repère | Signification |
|---|---|
| ⚪ | À inventorier / non porté, ou essai matériel non réalisé |
| 🟡 | Faisabilité étudiée, dépendance ou adaptation identifiée ; travail à terminer |
| 🔵 | Compilé et intégré statiquement dans Kodi ; pas encore un paquet autonome |
| 🟢 | Fonctionnement du paquet Orbis confirmé sur PS4, avec protocole et référence |
| 🔴 | Échec constaté ou incompatibilité démontrée ; raison et preuve obligatoires |
| ⚫ | Hors périmètre : agrégateur de compilation ou entrée non installable |

Les couleurs portent sur le statut affiché ; la qualification d'une fonctionnalité réelle, positive ou négative, est consignée dans la [grille PS4](https://github.com/Nabouna32/Kodi-PS4/blob/main/docs/suivi-tests-console.md) et référencée ici sans dupliquer les résultats. Un compilateur ou une archive ne donne jamais le vert. Les dix modules bleus sont les candidats prioritaires pour les futurs paquets indépendants, sous réserve de licence, ABI, chargement et tests.

- « — » en colonne recette : absent du catalogue de compilation de base à cette révision (les nombreux cores sont distribués séparément). Ce n'est pas un rejet.
- Imports : union des déclarations `requires/import` des variantes distribuées de cet ID. `ABI:` abrège exactement `kodi.binary.` ; versions indiquées telles que déclarées et « opt. » = optionnel. Cela n’inclut pas les dépendances de compilation C/C++ non déclarées dans l’index, à inventorier dans la source. Une liste d’imports vide n’est pas une preuve d’absence de dépendance de build. Une version différente entre variantes est conservée.
- Aucun test matériel supplémentaire, aucune activation implicite de source, de service ou d'extension. La présence d'un addon dans un catalogue n'établit ni sa portabilité, ni les droits de redistribution, ni la compatibilité des médias/protocoles.

## 🎧 Décodeurs audio (22 distribués)

| ID | Version(s) distribuée(s) | Recette officielle / source | État Orbis et imports déclarés |
|---|---|---|---|
| `audiodecoder.2sf` | 22.0.5 | [Piers](https://github.com/xbmc/audiodecoder.2sf/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/d070d6e89cec57e65ca4218daf52aa8f0b73db0a) | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.main ≥2.0.3, ABI:instance.audiodecoder ≥4.0.0 |
| `audiodecoder.asap` | 22.0.3 | [Piers](https://github.com/xbmc/audiodecoder.asap/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/1879b4cf77004dd0cd762d4d4f90cba75094ceee) | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.main ≥2.0.3, ABI:instance.audiodecoder ≥4.0.0 |
| `audiodecoder.dumb` | 22.0.3 | [Piers](https://github.com/xbmc/audiodecoder.dumb/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/9274995317720f1199d5526ffd66f9f1c6e2133d) | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.main ≥2.0.3, ABI:instance.audiodecoder ≥4.0.0 |
| `audiodecoder.gme` | 22.0.3 | [Piers](https://github.com/xbmc/audiodecoder.gme/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/d1b58e616c0adf9288bd751d74ce7883942c7c7a) | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.main ≥2.0.3, ABI:instance.audiodecoder ≥4.0.0 |
| `audiodecoder.gsf` | 22.0.3 | [Piers](https://github.com/xbmc/audiodecoder.gsf/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/d83157818445ce27372d830fd9be7ba6da309a2d) | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.main ≥2.0.3, ABI:instance.audiodecoder ≥4.0.0 |
| `audiodecoder.hvl` | 22.0.3 | [Piers](https://github.com/xbmc/audiodecoder.hvl/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/6397277bcceef1fda61031785a47f4e3d7f55772) | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.general ≥1.0.5, ABI:global.main ≥2.0.3, ABI:instance.audiodecoder ≥4.0.0 |
| `audiodecoder.modplug` | 22.0.2 | [Piers](https://github.com/xbmc/audiodecoder.modplug/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/a64648147ae82ebe6402e5eacbc59fb86d116a70) | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.main ≥2.0.3, ABI:instance.audiodecoder ≥4.0.0 |
| `audiodecoder.ncsf` | 22.0.3 | [Piers](https://github.com/xbmc/audiodecoder.ncsf/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/da54a7306ca00cea44faf38c4aa2badf5ca50a71) | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.main ≥2.0.3, ABI:instance.audiodecoder ≥4.0.0 |
| `audiodecoder.nosefart` | 22.0.3 | [Piers](https://github.com/xbmc/audiodecoder.nosefart/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/907f5b43a765a45e3453dd648cf35511a0787dd9) | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.main ≥2.0.3, ABI:global.tools ≥1.0.4, ABI:instance.audiodecoder ≥4.0.0 |
| `audiodecoder.openmpt` | 22.0.4 | [Piers](https://github.com/xbmc/audiodecoder.openmpt/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/d2a05989ec40eb356e9a1c5b16e10cc83f0cd00a) | ⚪ À inventorier ; Étude #801 / Kit #558 : provenance des médias de test non qualifiée, aucune archive ni média téléchargés.<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.main ≥2.0.3, ABI:instance.audiodecoder ≥4.0.0 |
| `audiodecoder.organya` | 22.0.3 | [Piers](https://github.com/xbmc/audiodecoder.organya/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/a516055f3d3e3fa831e88f892e5ccaeffbb565dd) | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.general ≥1.0.5, ABI:global.main ≥2.0.3, ABI:instance.audiodecoder ≥4.0.0 |
| `audiodecoder.qsf` | 22.0.2, 22.0.3 | [Piers](https://github.com/xbmc/audiodecoder.qsf/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/2f6f3b82f61e45f94d17d66d28cf7d1d5a6c5f25) | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.general ≥1.0.5, ABI:global.main ≥2.0.3, ABI:instance.audiodecoder ≥4.0.0 |
| `audiodecoder.sacd` | 22.0.6 | [Piers](https://github.com/xbmc/audiodecoder.sacd/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/738ec3c9103804b6465dbea13a0e96ffb3700a9a) | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.general ≥1.0.5, ABI:global.main ≥2.0.3, ABI:global.tools ≥1.0.4, ABI:instance.audiodecoder ≥4.0.0 |
| `audiodecoder.sidplay` | 22.0.3 | [Piers](https://github.com/xbmc/audiodecoder.sidplay/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/56be8a51085158b765f3beb2074b9e8297ecbc05) | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.main ≥2.0.3, ABI:instance.audiodecoder ≥4.0.0 |
| `audiodecoder.snesapu` | 22.0.3 | [Piers](https://github.com/xbmc/audiodecoder.snesapu/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/a10a2b7f87327af5712a2138b02d528e749615d0) | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.general ≥1.0.5, ABI:global.main ≥2.0.3, ABI:global.tools ≥1.0.4, ABI:instance.audiodecoder ≥4.0.0, vfs.rar |
| `audiodecoder.ssf` | 22.0.3 | [Piers](https://github.com/xbmc/audiodecoder.ssf/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/8d76ad2ee013f8c1bc91639e6c3893db56258485) | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.main ≥2.0.3, ABI:instance.audiodecoder ≥4.0.0 |
| `audiodecoder.stsound` | 22.0.3 | [Piers](https://github.com/xbmc/audiodecoder.stsound/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/1d92238775a5c4a6bbcd9ab80e8c053d20afb2f2) | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.main ≥2.0.3, ABI:instance.audiodecoder ≥4.0.0 |
| `audiodecoder.timidity` | 22.0.3 | [Piers](https://github.com/xbmc/audiodecoder.timidity/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/135701793b83f2defd16f1350919d209f0e15202) | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.general ≥1.0.5, ABI:global.main ≥2.0.3, ABI:global.tools ≥1.0.4, ABI:instance.audiodecoder ≥4.0.0 |
| `audiodecoder.upse` | 22.0.3 | [Piers](https://github.com/xbmc/audiodecoder.upse/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/83bcdb20bfe4d93371754184cfc5a93cefca38ee) | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.main ≥2.0.3, ABI:instance.audiodecoder ≥4.0.0 |
| `audiodecoder.usf` | 22.0.3 | [Piers](https://github.com/xbmc/audiodecoder.usf/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/bf0a8afa5b9d3954447cb8917bb6880623493136) | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.main ≥2.0.3, ABI:instance.audiodecoder ≥4.0.0 |
| `audiodecoder.vgmstream` | 22.0.3 | [Piers](https://github.com/xbmc/audiodecoder.vgmstream/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/f5fd2e32021a56839ff1929de82dfd56a883daca) | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.general ≥1.0.5, ABI:global.main ≥2.0.3, ABI:instance.audiodecoder ≥4.0.0 |
| `audiodecoder.wsr` | 22.0.3 | [Piers](https://github.com/xbmc/audiodecoder.wsr/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/45491792f0e40e63cee3ab53eae44034863c084a) | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.general ≥1.0.5, ABI:global.main ≥2.0.3, ABI:global.tools ≥1.0.4, ABI:instance.audiodecoder ≥4.0.0 |

## 🎙️ Encodeurs audio (4 distribués)

| ID | Version(s) distribuée(s) | Recette officielle / source | État Orbis et imports déclarés |
|---|---|---|---|
| `audioencoder.flac` | 22.0.5 | [Piers](https://github.com/xbmc/audioencoder.flac/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/b4aca922abf1179608d9e2fd44253ce325d8f506) | ⚪ À inventorier<br>Imports : ABI:global.main ≥2.0.3, ABI:instance.audioencoder ≥3.0.0 |
| `audioencoder.lame` | 22.0.3 | [Piers](https://github.com/xbmc/audioencoder.lame/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/02f622186a3837026a58002d5e6ecf0b691adffb) | ⚪ À inventorier<br>Imports : ABI:global.main ≥2.0.3, ABI:instance.audioencoder ≥3.0.0 |
| `audioencoder.vorbis` | 22.0.3 | [Piers](https://github.com/xbmc/audioencoder.vorbis/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/db7d68716cce4f25a813076fe6ce1f623d611ef4) | ⚪ À inventorier<br>Imports : ABI:global.main ≥2.0.3, ABI:instance.audioencoder ≥3.0.0 |
| `audioencoder.wav` | 22.0.3 | [Piers](https://github.com/xbmc/audioencoder.wav/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/bcc384e79728217282370716c9c97ff77ae2e988) | ⚪ À inventorier<br>Imports : ABI:global.main ≥2.0.3, ABI:instance.audioencoder ≥3.0.0 |

## 🎮 Jeux et clients RetroPlayer (159 distribués)

Les cores requièrent un adaptateur Libretro et des profils de manettes ; ne pas assimiler la présence de RetroPlayer à la compatibilité de ces modules. Aucun jeu, ROM ou BIOS n’a été acquis.

| ID | Version(s) distribuée(s) | Recette officielle / source | État Orbis et imports déclarés |
|---|---|---|---|
| `game.libretro` | 22.10.0 | [Piers](https://github.com/kodi-game/game.libretro/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/365140ce482b2686f64b5a526f4f8a773fe2caca) | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.general ≥1.0.6, ABI:global.main ≥2.0.4, ABI:global.network ≥1.0.4, ABI:global.tools ≥1.0.4, ABI:instance.game ≥8.5.0 |
| `game.libretro.2048` | 1.0.0.157 | [master](https://github.com/kodi-game/game.libretro.2048/tree/master) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/638d88607b04e6b63773a1f6949c7072466dc552) | ⚪ À inventorier<br>Imports : game.libretro ≥1.0.0 |
| `game.libretro.3dengine` | 1.0.0.32, 1.0.0.33 | — | ⚪ À inventorier<br>Imports : game.libretro ≥1.0.0 |
| `game.libretro.4do` | 1.3.2.13 | — | ⚪ À inventorier<br>Imports : game.controller.3do ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.81` | 1.0.0.37 | — | ⚪ À inventorier<br>Imports : game.libretro ≥1.0.0 |
| `game.libretro.a5200` | 2.0.2.28 | — | ⚪ À inventorier<br>Imports : game.controller.atari.5200 ≥1.0.32, game.libretro ≥1.0.0 |
| `game.libretro.atari800` | 7.0.0.51 | — | ⚪ À inventorier<br>Imports : game.controller.atari.5200 ≥1.0.32, game.controller.atari.800 ≥1.0.0, game.controller.keyboard ≥1.0.0, game.controller.mouse ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.beetle-bsnes` | 0.9.26.41 | — | ⚪ À inventorier<br>Imports : game.controller.snes ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.beetle-cygne` | 0.9.35.5 | — | ⚪ À inventorier<br>Imports : game.controller.ws ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.beetle-gba` | 0.9.36.40 | — | ⚪ À inventorier<br>Imports : game.controller.gba ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.beetle-lynx` | 1.24.0.63 | — | ⚪ À inventorier<br>Imports : game.controller.atari.lynx ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.beetle-ngp` | 1.29.0.49 | — | ⚪ À inventorier<br>Imports : game.controller.ngp ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.beetle-pce` | 1.29.0.41 | — | ⚪ À inventorier<br>Imports : game.controller.pce ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.beetle-pce-fast` | 1.31.0.72 | — | ⚪ À inventorier<br>Imports : game.controller.pce ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.beetle-pcfx` | 0.9.36.50 | — | ⚪ À inventorier<br>Imports : game.controller.pcfx ≥1.0.0, game.controller.pcfx.mouse ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.beetle-psx` | 0.9.44.96 | — | ⚪ À inventorier<br>Imports : game.controller.konami.justifier.ps ≥1.0.0, game.controller.ps.dualanalog ≥1.0.0, game.controller.ps.dualshock ≥1.0.0, game.controller.ps.gamepad ≥1.0.0, game.controller.ps.guncon.japan ≥1.0.0, game.controller.ps.guncon.western ≥1.0.0, game.controller.ps.mouse ≥1.0.0, game.controller.ps.multitap ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.beetle-saturn` | 1.32.1.67 | — | ⚪ À inventorier<br>Imports : game.controller.saturn ≥1.0.0, game.controller.saturn.3d.japan ≥1.0.0, game.controller.saturn.3d.western ≥1.0.0, game.controller.saturn.arcade.racer ≥1.0.0, game.controller.saturn.mission.stick ≥1.0.0, game.controller.saturn.mission.sticks ≥1.0.0, game.controller.saturn.mouse ≥1.0.0, game.controller.saturn.twin.stick ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.beetle-supergrafx` | 1.29.0.54 | — | ⚪ À inventorier<br>Imports : game.controller.pce ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.beetle-vb` | 1.31.0.50 | — | ⚪ À inventorier<br>Imports : game.libretro ≥1.0.0 |
| `game.libretro.beetle-wswan` | 0.9.35.57, 1.23.0.6 | — | ⚪ À inventorier<br>Imports : game.controller.ws ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.bk` | 1.0.0.39 | — | ⚪ À inventorier<br>Imports : game.controller.default ≥1.0.0, game.controller.elektronika.bk ≥1.0.0, game.controller.mouse ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.blastem` | 1.0.1.45 | — | ⚪ À inventorier<br>Imports : game.controller.genesis.6button ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.bluemsx` | 0.0.1.60 | — | ⚪ À inventorier<br>Imports : game.controller.msx.joystick ≥1.0.0, game.controller.msx.keyboard ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.bnes` | 0.83.0.38 | — | ⚪ À inventorier<br>Imports : game.controller.nes ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.boom3` | 1.5.0.40, 1.5.0.41 | — | ⚪ À inventorier<br>Imports : game.libretro ≥1.0.0 |
| `game.libretro.bsnes` | 115.0.0.32 | — | ⚪ À inventorier<br>Imports : game.controller.konami.justifier.player2 ≥1.0.0, game.controller.konami.justifier.snes ≥1.0.0, game.controller.snes ≥1.0.0, game.controller.snes.multitap ≥1.0.0, game.controller.snes.super.scope ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.bsnes-hd` | 10.6.0.20 | — | ⚪ À inventorier<br>Imports : game.controller.konami.justifier.player2 ≥1.0.0, game.controller.konami.justifier.snes ≥1.0.0, game.controller.snes ≥1.0.0, game.controller.snes.multitap ≥1.0.0, game.controller.snes.super.scope ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.bsnes-mercury-accuracy` | 0.94.0.24, 0.94.0.40, 0.94.0.43 | — | ⚪ À inventorier<br>Imports : game.controller.konami.justifier.player2 ≥1.0.0, game.controller.konami.justifier.snes ≥1.0.0, game.controller.snes ≥1.0.0, game.controller.snes.multitap ≥1.0.0, game.controller.snes.super.scope ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.bsnes-mercury-balanced` | 0.94.0.26, 0.94.0.42, 0.94.0.45 | — | ⚪ À inventorier<br>Imports : game.controller.konami.justifier.player2 ≥1.0.0, game.controller.konami.justifier.snes ≥1.0.0, game.controller.snes ≥1.0.0, game.controller.snes.multitap ≥1.0.0, game.controller.snes.super.scope ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.bsnes-mercury-performance` | 0.94.0.25, 0.94.0.45 | — | ⚪ À inventorier<br>Imports : game.controller.konami.justifier.player2 ≥1.0.0, game.controller.konami.justifier.snes ≥1.0.0, game.controller.snes ≥1.0.0, game.controller.snes.multitap ≥1.0.0, game.controller.snes.super.scope ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.bsnes2014-accuracy` | 0.94.0.30 | — | ⚪ À inventorier<br>Imports : game.controller.konami.justifier.player2 ≥1.0.0, game.controller.konami.justifier.snes ≥1.0.0, game.controller.snes ≥1.0.0, game.controller.snes.multitap ≥1.0.0, game.controller.snes.super.scope ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.bsnes2014-balanced` | 0.94.0.29 | — | ⚪ À inventorier<br>Imports : game.controller.konami.justifier.player2 ≥1.0.0, game.controller.konami.justifier.snes ≥1.0.0, game.controller.snes ≥1.0.0, game.controller.snes.multitap ≥1.0.0, game.controller.snes.super.scope ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.bsnes2014-performance` | 0.94.0.30 | — | ⚪ À inventorier<br>Imports : game.controller.konami.justifier.player2 ≥1.0.0, game.controller.konami.justifier.snes ≥1.0.0, game.controller.snes ≥1.0.0, game.controller.snes.multitap ≥1.0.0, game.controller.snes.super.scope ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.cannonball` | 0.191.0.45 | — | ⚪ À inventorier<br>Imports : game.libretro ≥1.0.0 |
| `game.libretro.cap32` | 4.5.4.56 | — | ⚪ À inventorier<br>Imports : game.controller.amstrad.joystick ≥1.0.0, game.controller.amstrad.keyboard ≥1.0.28, game.controller.mouse ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.chailove` | 1.3.0.28, 1.3.0.33 | — | ⚪ À inventorier<br>Imports : game.controller.default ≥1.0.5, game.controller.keyboard ≥1.0.0, game.controller.mouse ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.craft` | 0.0.1.32 | — | ⚪ À inventorier<br>Imports : game.libretro ≥1.0.0 |
| `game.libretro.crocods` | 0.0.1.37 | — | ⚪ À inventorier<br>Imports : game.controller.amstrad.joystick ≥1.0.0, game.controller.amstrad.keyboard ≥1.0.28, game.libretro ≥1.0.0 |
| `game.libretro.daphne` | 0.0.1.10, 0.0.1.12, 0.0.1.27 | — | ⚪ À inventorier<br>Imports : game.libretro ≥1.0.0 |
| `game.libretro.desmume` | 0.0.1.1, 0.0.1.44 | — | ⚪ À inventorier<br>Imports : game.controller.nds ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.desmume2015` | 0.0.1.11, 0.0.1.35 | — | ⚪ À inventorier<br>Imports : game.controller.nds ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.dinothawr` | 1.0.0.51 | — | ⚪ À inventorier<br>Imports : game.libretro ≥1.0.0 |
| `game.libretro.dolphin` | 1.0.0.1 | — | ⚪ À inventorier<br>Imports : game.controller.nes ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.dosbox` | 2026.12.01.39 | — | ⚪ À inventorier<br>Imports : game.libretro ≥1.0.0 |
| `game.libretro.dosbox-pure` | 1.0.0.47 | — | ⚪ À inventorier<br>Imports : game.libretro ≥1.0.0 |
| `game.libretro.ecwolf` | 0.01.0.45 | — | ⚪ À inventorier<br>Imports : game.libretro ≥1.0.0 |
| `game.libretro.ep128emu` | 1.2.13.32 | — | ⚪ À inventorier<br>Imports : game.controller.amstrad.joystick ≥1.0.0, game.controller.amstrad.keyboard ≥1.0.28, game.libretro ≥1.0.0 |
| `game.libretro.fbalpha` | 0.2.97.18 | — | ⚪ À inventorier<br>Imports : game.libretro ≥1.0.0 |
| `game.libretro.fbalpha2012` | 0.2.97.34, 0.2.97.42, 0.2.97.43 | — | ⚪ À inventorier<br>Imports : game.libretro ≥1.0.0 |
| `game.libretro.fbalpha2012-cps1` | 0.2.97.34 | — | ⚪ À inventorier<br>Imports : game.libretro ≥1.0.0 |
| `game.libretro.fbalpha2012-cps2` | 0.2.97.34 | — | ⚪ À inventorier<br>Imports : game.libretro ≥1.0.0 |
| `game.libretro.fbalpha2012-cps3` | 0.2.97.11, 0.2.97.19, 0.2.97.27, 0.2.97.29 | — | ⚪ À inventorier<br>Imports : game.libretro ≥1.0.0 |
| `game.libretro.fbalpha2012-neogeo` | 0.2.97.29 | — | ⚪ À inventorier<br>Imports : game.libretro ≥1.0.0 |
| `game.libretro.fbneo` | 1.0.0.114 | — | ⚪ À inventorier<br>Imports : game.libretro ≥1.0.0 |
| `game.libretro.fceumm` | 0.0.1.70 | — | ⚪ À inventorier<br>Imports : game.controller.nes ≥1.0.0, game.controller.nes.four.score ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.flycast` | 0.1.0.52, 0.1.0.71 | — | ⚪ À inventorier<br>Imports : game.controller.dreamcast ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.fmsx` | 6.0.0.52 | — | ⚪ À inventorier<br>Imports : game.controller.msx.joystick ≥1.0.0, game.controller.msx.keyboard ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.freechaf` | 1.0.0.38 | — | ⚪ À inventorier<br>Imports : game.controller.channelf ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.freeintv` | 1.2.0.43 | — | ⚪ À inventorier<br>Imports : game.controller.intellivision ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.frodo` | 0.0.1.39 | — | ⚪ À inventorier<br>Imports : game.controller.default ≥1.0.0, game.controller.keyboard ≥1.0.0, game.controller.mouse ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.fuse` | 1.6.0.50 | — | ⚪ À inventorier<br>Imports : game.controller.atari.2600 ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.galaxy` | 0.1.0.21 | — | ⚪ À inventorier<br>Imports : game.libretro ≥1.0.0 |
| `game.libretro.gambatte` | 0.5.0.75 | — | ⚪ À inventorier<br>Imports : game.controller.gameboy ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.gearboy` | 3.8.23.50 | — | ⚪ À inventorier<br>Imports : game.libretro ≥1.0.0 |
| `game.libretro.gearcoleco` | 1.8.2.49 | — | ⚪ À inventorier<br>Imports : game.controller.colecovision ≥1.0.0, game.controller.mouse ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.gearsystem` | 3.9.27.42 | — | ⚪ À inventorier<br>Imports : game.libretro ≥1.0.0 |
| `game.libretro.genplus` | 1.7.4.88 | — | ⚪ À inventorier<br>Imports : game.controller.genesis.3button ≥1.0.0, game.controller.genesis.4wayplay ≥1.0.0, game.controller.genesis.6button ≥1.0.0, game.controller.genesis.mouse ≥1.0.0, game.controller.genesis.teamplayer ≥1.0.0, game.libretro ≥1.0.0, resource.games.libretro.restricted ≥1.0.0 (opt.) |
| `game.libretro.genplus-wide` | 1.7.4.39 | — | ⚪ À inventorier<br>Imports : game.controller.genesis.3button ≥1.0.0, game.controller.genesis.4wayplay ≥1.0.0, game.controller.genesis.6button ≥1.0.0, game.controller.genesis.mouse ≥1.0.0, game.controller.genesis.teamplayer ≥1.0.0, game.libretro ≥1.0.0, resource.games.libretro.restricted ≥1.0.0 (opt.) |
| `game.libretro.gme` | 0.6.1.11, 0.6.1.12 | — | ⚪ À inventorier<br>Imports : game.controller.default ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.gong` | 1.0.0.29 | — | ⚪ À inventorier<br>Imports : game.controller.default ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.gpsp` | 1.1.0.60 | — | ⚪ À inventorier<br>Imports : game.libretro ≥1.0.0 |
| `game.libretro.gw` | 1.6.3.40 | — | ⚪ À inventorier<br>Imports : game.controller.snes ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.handy` | 0.97.0.51 | — | ⚪ À inventorier<br>Imports : game.controller.atari.lynx ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.hatari` | 2.6.1.52 | — | ⚪ À inventorier<br>Imports : game.controller.atari.2600 ≥1.0.0, game.controller.keyboard ≥1.0.0, game.controller.mouse ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.hbmame` | 0.220.0.12 | — | ⚪ À inventorier<br>Imports : game.libretro ≥1.0.0 |
| `game.libretro.lrps2` | 2.0.0.23 | — | ⚪ À inventorier<br>Imports : game.controller.ps.dualanalog ≥1.0.0, game.controller.ps.dualshock ≥1.0.0, game.controller.ps.gamepad ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.lutro` | 0.0.1.45, 0.0.1.47, 0.0.1.48, 0.0.1.49 | — | ⚪ À inventorier<br>Imports : game.controller.default ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.mame2000` | 0.37.0.49 | — | ⚪ À inventorier<br>Imports : game.libretro ≥1.0.0 |
| `game.libretro.mame2003` | 0.78.0.74 | — | ⚪ À inventorier<br>Imports : game.libretro ≥1.0.0 |
| `game.libretro.mame2003_midway` | 0.78.0.33 | — | ⚪ À inventorier<br>Imports : game.libretro ≥1.0.0 |
| `game.libretro.mame2003_plus` | 0.0.1.113 | — | ⚪ À inventorier<br>Imports : game.libretro ≥1.0.0 |
| `game.libretro.mame2010` | 0.139.0.30, 0.139.0.40 | — | ⚪ À inventorier<br>Imports : game.libretro ≥1.0.0 |
| `game.libretro.mame2014` | 0.159.0.1 | — | ⚪ À inventorier<br>Imports : game.libretro ≥1.0.0 |
| `game.libretro.mame2015` | 0.160.0.7 | — | ⚪ À inventorier<br>Imports : game.libretro ≥1.0.0 |
| `game.libretro.melonds` | 0.9.3.53 | — | ⚪ À inventorier<br>Imports : game.controller.nds ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.meowpc98` | 0.86.0.33 | — | ⚪ À inventorier<br>Imports : game.libretro ≥1.0.0 |
| `game.libretro.mesen` | 0.9.9.48 | — | ⚪ À inventorier<br>Imports : game.libretro ≥1.0.0 |
| `game.libretro.mesen-s` | 0.4.0.28 | — | ⚪ À inventorier<br>Imports : game.libretro ≥1.0.0 |
| `game.libretro.meteor` | 1.4.0.35 | — | ⚪ À inventorier<br>Imports : game.controller.gba ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.mgba` | 0.11.0.62 | — | ⚪ À inventorier<br>Imports : game.controller.gba ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.minivmac` | 0.0.1.20 | — | ⚪ À inventorier<br>Imports : game.libretro ≥1.0.0 |
| `game.libretro.mrboom` | 5.5.0.170 | [master](https://github.com/kodi-game/game.libretro.mrboom/tree/master) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/9fce797883c557d601442a996958623ccea5ae87) | ⚪ À inventorier<br>Imports : game.controller.default ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.mu` | 1.3.3.42 | — | ⚪ À inventorier<br>Imports : game.controller.default ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.mupen64plus` | 2.8.0.24 | — | ⚪ À inventorier<br>Imports : game.controller.n64 ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.mupen64plus-nx` | 3.0.0.70 | — | ⚪ À inventorier<br>Imports : game.controller.n64 ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.neocd` | 2022.0.0.35 | — | ⚪ À inventorier<br>Imports : game.controller.arcade.neogeo ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.nestopia` | 2.0.0.71 | — | ⚪ À inventorier<br>Imports : game.controller.nes ≥1.0.0, game.controller.nes.zapper ≥1.0.0 (opt.), game.libretro ≥1.0.0 |
| `game.libretro.nx` | 1.0.0.50 | — | ⚪ À inventorier<br>Imports : game.controller.default ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.o2em` | 1.18.0.59 | — | ⚪ À inventorier<br>Imports : game.controller.keyboard ≥1.0.0, game.controller.odyssey2 ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.oberon` | 0.0.1.30 | — | ⚪ À inventorier<br>Imports : game.libretro ≥1.0.0 |
| `game.libretro.openlara` | 1.0.0.12, 1.0.0.28, 1.0.0.9 | — | ⚪ À inventorier<br>Imports : game.libretro ≥1.0.0 |
| `game.libretro.opera` | 1.0.0.65 | — | ⚪ À inventorier<br>Imports : game.controller.3do ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.parallel_n64` | 1.0.0.53, 2.14.6.48 | — | ⚪ À inventorier<br>Imports : game.libretro ≥1.0.0 |
| `game.libretro.pcsx-rearmed` | 26.0.0.86 | — | ⚪ À inventorier<br>Imports : game.controller.ps.dualanalog ≥1.0.0, game.controller.ps.dualshock ≥1.0.0, game.controller.ps.gamepad ≥1.0.0, game.controller.ps.guncon.japan ≥1.0.0, game.controller.ps.guncon.western ≥1.0.0, game.controller.ps.mouse ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.picodrive` | 2.05.0.65 | — | ⚪ À inventorier<br>Imports : game.controller.genesis.3button ≥1.0.0, game.controller.genesis.6button ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.pocketcdg` | 0.0.1.40 | — | ⚪ À inventorier<br>Imports : game.libretro ≥1.0.0 |
| `game.libretro.pokemini` | 0.60.0.51 | — | ⚪ À inventorier<br>Imports : game.controller.default ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.potator` | 1.0.5.31 | — | ⚪ À inventorier<br>Imports : game.controller.supervision ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.prboom` | 2.5.0.66 | — | ⚪ À inventorier<br>Imports : game.controller.default ≥1.0.0, game.controller.keyboard ≥1.0.0, game.controller.mouse ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.prosystem` | 1.3.0.52 | — | ⚪ À inventorier<br>Imports : game.controller.atari.7800.gamepad ≥1.0.0, game.controller.atari.7800.proline ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.px68k` | 0.15.0.45 | — | ⚪ À inventorier<br>Imports : game.controller.keyboard ≥1.0.0, game.controller.mouse ≥1.0.0, game.controller.msx.joystick ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.quasi88` | 0.6.4.46 | — | ⚪ À inventorier<br>Imports : game.controller.default ≥1.0.0, game.controller.keyboard ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.quicknes` | 1.0.0.55 | — | ⚪ À inventorier<br>Imports : game.controller.nes ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.race` | 2.16.0.41 | — | ⚪ À inventorier<br>Imports : game.libretro ≥1.0.0 |
| `game.libretro.reicast` | 0.1.0.15, 0.1.0.16, 0.1.0.22 | — | ⚪ À inventorier<br>Imports : game.controller.dreamcast ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.reminiscence` | 0.3.6.34 | — | ⚪ À inventorier<br>Imports : game.libretro ≥1.0.0 |
| `game.libretro.remotejoy` | 1.0.0.2, 1.0.0.29, 1.0.0.33, 1.0.0.4 | — | ⚪ À inventorier<br>Imports : game.libretro ≥1.0.0 |
| `game.libretro.retro8` | 0.1.0.34 | — | ⚪ À inventorier<br>Imports : game.controller.default ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.same_cdi` | 0.287.0.22 | — | ⚪ À inventorier<br>Imports : game.libretro ≥1.0.0 |
| `game.libretro.sameboy` | 0.15.4.54 | — | ⚪ À inventorier<br>Imports : game.controller.gameboy ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.scummvm` | 2.10.0.50, 2.10.0.51, 2.10.0.52 | — | ⚪ À inventorier<br>Imports : game.controller.default ≥1.0.0, game.controller.keyboard ≥1.0.0, game.controller.mouse ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.smsplus-gx` | 1.8.0.44 | — | ⚪ À inventorier<br>Imports : game.libretro ≥1.0.0 |
| `game.libretro.snes9x` | 1.63.0.66 | — | ⚪ À inventorier<br>Imports : game.controller.konami.justifier.snes ≥1.0.0, game.controller.snes ≥1.0.0, game.controller.snes.mouse ≥1.0.0, game.controller.snes.multitap ≥1.0.0, game.controller.snes.super.scope ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.snes9x2002` | 7.2.0.55 | — | ⚪ À inventorier<br>Imports : game.controller.konami.justifier.snes ≥1.0.0, game.controller.snes ≥1.0.0, game.controller.snes.mouse ≥1.0.0, game.controller.snes.multitap ≥1.0.0, game.controller.snes.super.scope ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.snes9x2010` | 1.52.4.60 | — | ⚪ À inventorier<br>Imports : game.controller.konami.justifier.snes ≥1.0.0, game.controller.snes ≥1.0.0, game.controller.snes.mouse ≥1.0.0, game.controller.snes.multitap ≥1.0.0, game.controller.snes.super.scope ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.stella` | 8.0.0.93 | — | ⚪ À inventorier<br>Imports : game.controller.atari.2600 ≥1.0.0, game.controller.atari.xges.xg1 ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.stella2014` | 3.9.3.6 | — | ⚪ À inventorier<br>Imports : game.controller.atari.2600 ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.stella2023` | 7.0.0.6 | — | ⚪ À inventorier<br>Imports : game.controller.atari.2600 ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.supafaust` | 1.29.0.47 | — | ⚪ À inventorier<br>Imports : game.controller.snes ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.swanstation` | 1.0.0.44 | — | ⚪ À inventorier<br>Imports : game.controller.ps.dualanalog ≥1.0.0, game.controller.ps.dualshock ≥1.0.0, game.controller.ps.gamepad ≥1.0.0, game.controller.ps.guncon.japan ≥1.0.0, game.controller.ps.guncon.western ≥1.0.0, game.controller.ps.mouse ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.tgbdual` | 0.8.3.48 | — | ⚪ À inventorier<br>Imports : game.controller.gameboy ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.theodore` | 0.0.1.49 | — | ⚪ À inventorier<br>Imports : game.libretro ≥1.0.0 |
| `game.libretro.thepowdertoy` | 92.5.336.40 | — | ⚪ À inventorier<br>Imports : game.libretro ≥1.0.0 |
| `game.libretro.tyrquake` | 0.62.0.63 | — | ⚪ À inventorier<br>Imports : game.controller.default ≥1.0.0, game.controller.keyboard ≥1.0.0, game.controller.mouse ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.uae` | 5.3.1.107 | — | ⚪ À inventorier<br>Imports : game.controller.amiga.cd32 ≥1.0.0, game.controller.amiga.pro.joystick ≥1.0.0, game.controller.keyboard ≥1.0.0, game.controller.mouse ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.uae2021` | 2.6.1.15 | — | ⚪ À inventorier<br>Imports : game.controller.amiga.cd32 ≥1.0.0, game.controller.amiga.pro.joystick ≥1.0.0, game.controller.keyboard ≥1.0.0, game.controller.mouse ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.uae4arm` | 0.5.0.13 | — | ⚪ À inventorier<br>Imports : game.controller.default ≥1.0.0, game.controller.keyboard ≥1.0.0, game.controller.mouse ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.uzem` | 2.0.0.36, 2.0.0.39 | — | ⚪ À inventorier<br>Imports : game.libretro ≥1.0.0 |
| `game.libretro.vba-next` | 1.0.2.54 | — | ⚪ À inventorier<br>Imports : game.controller.gba ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.vbam` | 2.2.3.71, 2.2.3.75 | — | ⚪ À inventorier<br>Imports : game.controller.gba ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.vecx` | 1.2.0.55 | — | ⚪ À inventorier<br>Imports : game.controller.vectrex ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.vemulator` | 0.1.0.30 | — | ⚪ À inventorier<br>Imports : game.libretro ≥1.0.0 |
| `game.libretro.vice` | 3.8.0.8 | — | ⚪ À inventorier<br>Imports : game.controller.default ≥1.0.0, game.controller.keyboard ≥1.0.0, game.controller.mouse ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.vice_x128` | 3.10.0.44 | — | ⚪ À inventorier<br>Imports : game.controller.default ≥1.0.0, game.controller.keyboard ≥1.0.0, game.controller.mouse ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.vice_x64` | 3.10.0.82 | — | ⚪ À inventorier<br>Imports : game.controller.default ≥1.0.0, game.controller.keyboard ≥1.0.0, game.controller.mouse ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.vice_x64dtv` | 3.10.0.45 | — | ⚪ À inventorier<br>Imports : game.controller.default ≥1.0.0, game.controller.keyboard ≥1.0.0, game.controller.mouse ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.vice_x64sc` | 3.10.0.44 | — | ⚪ À inventorier<br>Imports : game.controller.default ≥1.0.0, game.controller.keyboard ≥1.0.0, game.controller.mouse ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.vice_xcbm2` | 3.10.0.48 | — | ⚪ À inventorier<br>Imports : game.controller.default ≥1.0.0, game.controller.keyboard ≥1.0.0, game.controller.mouse ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.vice_xcbm5x0` | 3.10.0.48 | — | ⚪ À inventorier<br>Imports : game.controller.default ≥1.0.0, game.controller.keyboard ≥1.0.0, game.controller.mouse ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.vice_xpet` | 3.10.0.48 | — | ⚪ À inventorier<br>Imports : game.controller.default ≥1.0.0, game.controller.keyboard ≥1.0.0, game.controller.mouse ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.vice_xplus4` | 3.10.0.49 | — | ⚪ À inventorier<br>Imports : game.controller.default ≥1.0.0, game.controller.keyboard ≥1.0.0, game.controller.mouse ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.vice_xscpu64` | 3.10.0.45 | — | ⚪ À inventorier<br>Imports : game.controller.default ≥1.0.0, game.controller.keyboard ≥1.0.0, game.controller.mouse ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.vice_xvic` | 3.10.0.48 | — | ⚪ À inventorier<br>Imports : game.controller.default ≥1.0.0, game.controller.keyboard ≥1.0.0, game.controller.mouse ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.virtualjaguar` | 3.15.0.63 | — | ⚪ À inventorier<br>Imports : game.controller.default ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.xmil` | 0.60.0.48 | — | ⚪ À inventorier<br>Imports : game.libretro ≥1.0.0 |
| `game.libretro.xrick` | 0.21212.0.56 | — | ⚪ À inventorier<br>Imports : game.controller.default ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.yabasanshiro` | 3.4.2.22 | — | ⚪ À inventorier<br>Imports : game.controller.saturn ≥1.0.0, game.controller.saturn.3d.japan ≥1.0.0, game.controller.saturn.3d.western ≥1.0.0, game.controller.saturn.multitap ≥1.0.0, game.libretro ≥1.0.0 |
| `game.libretro.yabause` | 0.9.15.82 | — | ⚪ À inventorier<br>Imports : game.controller.saturn ≥1.0.0, game.controller.saturn.3d.japan ≥1.0.0, game.controller.saturn.3d.western ≥1.0.0, game.controller.saturn.multitap ≥1.0.0, game.libretro ≥1.0.0 |
| `game.shader.presets` | 22.1.4, 22.1.5 | [Piers](https://github.com/kodi-game/game.shader.presets/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/e365c5cebdaba32e2f2cd6d83fd5ab576031b74a) | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.main ≥2.0.3, ABI:global.main ≥2.0.4, ABI:instance.shaderpreset ≥1.1.0 |

## 🖼️ Décodeurs d’images (4 distribués)

| ID | Version(s) distribuée(s) | Recette officielle / source | État Orbis et imports déclarés |
|---|---|---|---|
| `imagedecoder.heif` | 22.1.3 | [Piers](https://github.com/xbmc/imagedecoder.heif/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/6d3e61ccdfe733d0743e596e734ec0546c365491) | ⚪ À inventorier ; Le cœur possède déjà le chemin FFmpeg AVIF/HEIF ; l’addon distinct ne l’est pas.<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.main ≥2.0.3, ABI:instance.imagedecoder ≥3.1.0 |
| `imagedecoder.mpo` | 22.1.1 | [Piers](https://github.com/xbmc/imagedecoder.mpo/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/fcd964e9c2836cef500edb6a585c84b4c18a3c6a) | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.main ≥2.0.3, ABI:instance.imagedecoder ≥3.1.0 |
| `imagedecoder.raw` | 22.1.1 | [Piers](https://github.com/xbmc/imagedecoder.raw/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/e99eeac336b49e50b7a7145f8bdcfb0bd89cbc74) | 🔵 Intégré statique 22.1.1-Piers ; [Kodi #800](https://github.com/Nabouna32/Kodi-PS4/pull/800) · ⚪<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.main ≥2.0.3, ABI:instance.imagedecoder ≥3.1.0 |
| `imagedecoder.svg` | 22.0.3 | [Piers](https://github.com/xbmc/imagedecoder.svg/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/eec51ac39e6079bfec3fe837e4799464d22b6533) | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.main ≥2.0.4, ABI:instance.imagedecoder ≥3.1.0 |

## 🎬 InputStream (3 distribués)

| ID | Version(s) distribuée(s) | Recette officielle / source | État Orbis et imports déclarés |
|---|---|---|---|
| `inputstream.adaptive` | 22.3.25 | [Piers](https://github.com/xbmc/inputstream.adaptive/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/60891854ac89da7f5e806d595f18eb8a618afaa0) | 🔵 Intégré statique 22.3.25-Piers ; [Kodi #795](https://github.com/Nabouna32/Kodi-PS4/pull/795) · ⚪<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.gui ≥5.15.1, ABI:global.main ≥2.0.4, ABI:global.tools ≥1.0.4, ABI:instance.inputstream ≥3.4.1, ABI:instance.videocodec ≥2.2.1 |
| `inputstream.ffmpegdirect` | 22.2.12 | [Piers](https://github.com/xbmc/inputstream.ffmpegdirect/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/3e692660b80da6ed22a8eca21d54f7bf0637bb29) | 🔵 Intégré statique 22.2.12-Piers ; [Kodi #784](https://github.com/Nabouna32/Kodi-PS4/pull/784) · ⚪<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.general ≥1.0.6, ABI:global.main ≥2.0.4, ABI:global.network ≥1.0.4, ABI:global.tools ≥1.0.4, ABI:instance.inputstream ≥3.4.1 |
| `inputstream.rtmp` | 22.1.3 | [Piers](https://github.com/xbmc/inputstream.rtmp/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/7b56c3a009ce78dc037d432ebeefb5c519ca884e) | 🔵 Intégré statique 22.1.3-Piers ; [Kodi #734](https://github.com/Nabouna32/Kodi-PS4/pull/734) · ⚪<br>Imports : ABI:global.general ≥1.0.5, ABI:global.main ≥2.0.3, ABI:instance.inputstream ≥3.4.0 |

## 🎮 Périphériques (1 distribués + 1 recette(s) seules)

| ID | Version(s) distribuée(s) | Recette officielle / source | État Orbis et imports déclarés |
|---|---|---|---|
| `peripheral.joystick` | 22.1.1 | [Piers](https://github.com/xbmc/peripheral.joystick/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/2122e623a7a4bec6d1ca8f3c19616d825c13c6d0) | ⚪ À inventorier ; Primitives et profils de manette natifs dans le cœur distincts de cet addon.<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.general ≥1.0.6, ABI:global.main ≥2.0.4, ABI:global.tools ≥1.0.4, ABI:instance.peripheral ≥3.0.2 |
| `peripheral.xarcade` | — (recette seule) | [Piers](https://github.com/kodi-game/peripheral.xarcade/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/3fe196ca5776fd62104e4fb068aeed913b1492aa) | ⚪ À inventorier ; Recette officielle Piers sans variante distribuée dans l’index.<br>Imports : indisponibles dans l’index distribué. |

## 📺 Clients PVR (26 distribués)

| ID | Version(s) distribuée(s) | Recette officielle / source | État Orbis et imports déclarés |
|---|---|---|---|
| `pvr.argustv` | 22.3.4 | [Piers](https://github.com/kodi-pvr/pvr.argustv/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/a7fe89416267cd07850e9f1d517d1d88edfc5c9f) | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.general ≥1.0.5, ABI:global.main ≥2.0.3, ABI:global.tools ≥1.0.4, ABI:instance.pvr ≥9.2.0 |
| `pvr.demo` | 22.4.5 | [Piers](https://github.com/kodi-pvr/pvr.demo/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/a70536ecef9901358453ac9ce4012f62ba03b1c0) | ⚪ À inventorier<br>Imports : ABI:global.general ≥1.0.5, ABI:global.main ≥2.0.3, ABI:instance.pvr ≥9.2.0 |
| `pvr.dvblink` | 22.3.2 | [Piers](https://github.com/kodi-pvr/pvr.dvblink/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/21f2becafc42379e7481a2fb8fbd2f78ceadb421) | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.general ≥1.0.5, ABI:global.gui ≥5.15.1, ABI:global.main ≥2.0.3, ABI:instance.inputstream ≥3.4.0, ABI:instance.pvr ≥9.2.0 |
| `pvr.dvbviewer` | 22.4.0 | [Piers](https://github.com/kodi-pvr/pvr.dvbviewer/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/3fdd56681d44db925bc69f6b8802adc9d652698f) | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.general ≥1.0.6, ABI:global.main ≥2.0.4, ABI:global.network ≥1.0.4, ABI:global.tools ≥1.0.4, ABI:instance.inputstream ≥3.4.1, ABI:instance.pvr ≥9.2.0 |
| `pvr.filmon` | 22.2.5 | [Piers](https://github.com/kodi-pvr/pvr.filmon/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/6e9aba143166377c34ba188ec026ce21f8ff555c) | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.general ≥1.0.5, ABI:global.main ≥2.0.3, ABI:instance.pvr ≥9.2.0 |
| `pvr.freebox` | 22.2.2 | [Piers](https://github.com/aassif/pvr.freebox/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/c0b1937c71fcb5dd353b7e32e7e5b9112f21ad1c) | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.general ≥1.0.5, ABI:global.gui ≥5.15.1, ABI:global.main ≥2.0.4, ABI:global.network ≥1.0.4, ABI:global.tools ≥1.0.4, ABI:instance.pvr ≥9.2.0 |
| `pvr.hdhomerun` | 22.2.7 | [Piers](https://github.com/kodi-pvr/pvr.hdhomerun/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/e59b83477b65e8e03a91b9c0855aaab258aff0d1) | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.general ≥1.0.5, ABI:global.main ≥2.0.3, ABI:global.tools ≥1.0.4, ABI:instance.pvr ≥9.2.0 |
| `pvr.hts` | 22.9.8 | [Piers](https://github.com/kodi-pvr/pvr.hts/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/ab2f6be1ef09b15b9bac0d4f45d75e0d13b90c04) | 🔵 Intégré statique 22.9.8-Piers ; [Kodi #798](https://github.com/Nabouna32/Kodi-PS4/pull/798) · ⚪<br>Imports : ABI:global.general ≥1.0.6, ABI:global.main ≥2.0.4, ABI:global.network ≥1.0.4, ABI:global.tools ≥1.0.4, ABI:instance.inputstream ≥3.4.1, ABI:instance.pvr ≥9.2.0 |
| `pvr.iptvsimple` | 22.7.1 | [Piers](https://github.com/kodi-pvr/pvr.iptvsimple/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/c08ecc3b7c52dc4b3352c87d77aeebf1c7b94a07) | 🔵 Intégré statique 22.7.1-Piers ; [Kodi #735](https://github.com/Nabouna32/Kodi-PS4/pull/735) · ⚪<br>Imports : inputstream.adaptive, inputstream.ffmpegdirect, inputstream.rtmp, ABI:global.filesystem ≥1.1.11, ABI:global.general ≥1.0.6, ABI:global.main ≥2.0.4, ABI:global.network ≥1.0.4, ABI:global.tools ≥1.0.4, ABI:instance.pvr ≥9.2.0 |
| `pvr.kofin` | 22.20.1 | [Piers](https://github.com/kodi-pvr/pvr.kofin/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/c52f47531f9cf777119af55901f9e3038634f185) | ⚪ À inventorier<br>Imports : inputstream.adaptive ≥22.0.0 (opt.), inputstream.ffmpegdirect ≥22.0.0 (opt.), ABI:global.filesystem ≥1.1.11, ABI:global.general ≥1.0.6, ABI:global.gui ≥5.15.1, ABI:global.main ≥2.0.4, ABI:global.network ≥1.0.4, ABI:global.tools ≥1.0.4, ABI:instance.pvr ≥9.2.0, xbmc.python ≥3.0.1 |
| `pvr.mediaportal.tvserver` | 22.2.5 | [Piers](https://github.com/kodi-pvr/pvr.mediaportal.tvserver/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/c41e00f64ed13bd1d4d28e80955369a4ca916389) | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.general ≥1.0.5, ABI:global.gui ≥5.15.1, ABI:global.main ≥2.0.3, ABI:global.tools ≥1.0.4, ABI:instance.pvr ≥9.2.0 |
| `pvr.mythtv` | 22.3.19 | [Piers](https://github.com/janbar/pvr.mythtv/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/97c8acadb05978fe63235ff52d04f05e0d100bbb) | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.general ≥1.0.6, ABI:global.gui ≥5.15.1, ABI:global.main ≥2.0.4, ABI:global.network ≥1.0.4, ABI:instance.pvr ≥9.2.0 |
| `pvr.nextpvr` | 22.6.2 | [Piers](https://github.com/kodi-pvr/pvr.nextpvr/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/f3c3d0c9603c51b9661aa2ac416f1e8407987dfb) | ⚪ À inventorier ; Étude #823, version distribuée 22.6.2 (premier audit 22.6.1), pas de connexion réelle.<br>Imports : inputstream.ffmpegdirect (opt.), ABI:global.filesystem ≥1.1.11, ABI:global.general ≥1.0.5, ABI:global.gui ≥5.15.1, ABI:global.main ≥2.0.3, ABI:global.network ≥1.0.4, ABI:global.tools ≥1.0.4, ABI:instance.pvr ≥9.2.0 |
| `pvr.njoy` | 22.2.4 | [Piers](https://github.com/kodi-pvr/pvr.njoy/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/6cebc1510c601d57fcda3f98fc5f4e8b70dbb0d4) | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.main ≥2.0.3, ABI:instance.pvr ≥9.2.0 |
| `pvr.octonet` | 22.2.1 | [Piers](https://github.com/DigitalDevices/pvr.octonet/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/e915beaaa91afad18a7baf960297ba82eff04ffe) | ⚪ À inventorier<br>Imports : inputstream.ffmpegdirect, ABI:global.filesystem ≥1.1.11, ABI:global.general ≥1.0.5, ABI:global.main ≥2.0.3, ABI:instance.pvr ≥9.2.0 |
| `pvr.pctv` | 22.2.5 | [Piers](https://github.com/kodi-pvr/pvr.pctv/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/d0d96df28fc0f3070226ae116d032959a4c53f19) | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.general ≥1.0.5, ABI:global.main ≥2.0.3, ABI:global.tools ≥1.0.4, ABI:instance.pvr ≥9.2.0 |
| `pvr.plutotv` | 22.3.2 | [Piers](https://github.com/kodi-pvr/pvr.plutotv/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/98dfc362cad61de5601458215213f33fc7e32065) | ⚪ À inventorier<br>Imports : inputstream.adaptive, ABI:global.filesystem ≥1.1.11, ABI:global.main ≥2.0.3, ABI:global.tools ≥1.0.4, ABI:instance.pvr ≥9.2.0 |
| `pvr.sledovanitv.cz` | 22.7.1 | [Piers](https://github.com/palinek/pvr.sledovanitv.cz/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/4fe4a9f20b3b71567f56769d32a987af3b88ecf9) | ⚪ À inventorier<br>Imports : inputstream.adaptive (opt.), ABI:global.filesystem ≥1.1.11, ABI:global.general ≥1.0.6, ABI:global.gui ≥5.15.1, ABI:global.main ≥2.0.4, ABI:instance.pvr ≥9.2.0 |
| `pvr.stalker` | 22.2.7 | [Piers](https://github.com/kodi-pvr/pvr.stalker/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/80b7fa82f075dc3340068ab7a924213c893534f8) | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.general ≥1.0.5, ABI:global.main ≥2.0.3, ABI:global.tools ≥1.0.4, ABI:instance.pvr ≥9.2.0 |
| `pvr.teleboy` | 22.2.2 | [Piers](https://github.com/rbuehlma/pvr.teleboy/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/08d9a37660f0d8f4767f61077fd2710b47270cab) | ⚪ À inventorier<br>Imports : inputstream.adaptive, ABI:global.filesystem ≥1.1.11, ABI:global.general ≥1.0.5, ABI:global.main ≥2.0.3, ABI:instance.pvr ≥9.2.0, script.module.inputstreamhelper ≥0.5.8 |
| `pvr.vbox` | 22.2.5 | [Piers](https://github.com/kodi-pvr/pvr.vbox/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/8134c1e9432939b823a5ce5d2dea8c7fbf28fdac) | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.general ≥1.0.5, ABI:global.main ≥2.0.3, ABI:global.tools ≥1.0.4, ABI:instance.pvr ≥9.2.0 |
| `pvr.vdr.vnsi` | 22.3.3 | [Piers](https://github.com/kodi-pvr/pvr.vdr.vnsi/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/07d6b8f674af47e34df5ee36ec4ad4fb48824363) | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.general ≥1.0.5, ABI:global.gui ≥5.15.1, ABI:global.main ≥2.0.3, ABI:global.network ≥1.0.4, ABI:instance.inputstream ≥3.4.0, ABI:instance.pvr ≥9.2.0 |
| `pvr.vuplus` | 22.3.8 | [Piers](https://github.com/kodi-pvr/pvr.vuplus/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/2e1b6448e35f95ebd89302fee0e6e251b0e11d74) | 🔵 Intégré statique 22.3.8-Piers ; [Kodi #821](https://github.com/Nabouna32/Kodi-PS4/pull/821) · ⚪<br>Imports : inputstream.ffmpegdirect, ABI:global.filesystem ≥1.1.11, ABI:global.general ≥1.0.6, ABI:global.main ≥2.0.4, ABI:global.network ≥1.0.4, ABI:global.tools ≥1.0.4, ABI:instance.pvr ≥9.2.0 |
| `pvr.waipu` | 22.11.1 | [Piers](https://github.com/flubshi/pvr.waipu/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/7a065017fe4389bda033b64d8a4316fcf2b125d0) | ⚪ À inventorier<br>Imports : inputstream.adaptive, inputstream.ffmpegdirect (opt.), ABI:global.filesystem ≥1.1.11, ABI:global.general ≥1.0.6, ABI:global.gui ≥5.15.1, ABI:global.main ≥2.0.4, ABI:global.network ≥1.0.4, ABI:global.tools ≥1.0.4, ABI:instance.pvr ≥9.2.0, script.module.inputstreamhelper ≥0.5.5 |
| `pvr.wmc` | 22.2.5 | [Piers](https://github.com/kodi-pvr/pvr.wmc/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/5669c69b1d9a37e5d529af9b8623387a3a82c363) | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.general ≥1.0.5, ABI:global.main ≥2.0.3, ABI:global.network ≥1.0.4, ABI:instance.pvr ≥9.2.0 |
| `pvr.zattoo` | 22.2.4 | [Piers](https://github.com/rbuehlma/pvr.zattoo/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/4533d60634621859e1384204be179d9c88a3e93e) | ⚪ À inventorier<br>Imports : inputstream.adaptive, ABI:global.filesystem ≥1.1.11, ABI:global.general ≥1.0.6, ABI:global.main ≥2.0.4, ABI:instance.pvr ≥9.2.0, script.module.inputstreamhelper ≥0.5.8 |

## 🌌 Économiseurs d’écran (32 distribués + 1 recette(s) seules)

| ID | Version(s) distribuée(s) | Recette officielle / source | État Orbis et imports déclarés |
|---|---|---|---|
| `screensaver.asteroids` | 22.0.6 | [Piers](https://github.com/xbmc/screensaver.asteroids/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/895190464e05fc0683beef5ac6d7a7365980b914) | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.gui ≥5.15.1, ABI:global.main ≥2.0.3, ABI:instance.screensaver ≥2.2.0 |
| `screensaver.asterwave` | 22.0.5 | [Piers](https://github.com/xbmc/screensaver.asterwave/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/21f3958d8c324faa0defa653975f8f5166538fa3) | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.gui ≥5.15.1, ABI:global.main ≥2.0.3, ABI:instance.screensaver ≥2.2.0 |
| `screensaver.biogenesis` | 22.0.6 | [Piers](https://github.com/xbmc/screensaver.biogenesis/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/3f0de3f0d77b864571f215379bbcc114d791d9cf) | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.gui ≥5.15.1, ABI:global.main ≥2.0.3, ABI:instance.screensaver ≥2.2.0 |
| `screensaver.cpblobs` | 22.0.3 | [Piers](https://github.com/xbmc/screensaver.cpblobs/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/bc9ad7f025f9cdae2d8a717e55bf29cbc5d8b1e6) | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.gui ≥5.15.1, ABI:global.main ≥2.0.3, ABI:instance.screensaver ≥2.2.0 |
| `screensaver.greynetic` | 22.0.6 | [Piers](https://github.com/xbmc/screensaver.greynetic/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/b6d151938e8e94671cc8bc6be15848775f4dea6b) | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.gui ≥5.15.1, ABI:global.main ≥2.0.3, ABI:instance.screensaver ≥2.2.0 |
| `screensaver.matrixtrails` | 22.0.5 | [Piers](https://github.com/xbmc/screensaver.matrixtrails/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/8d85eea72f89ef0d20a933df94c6052ebbf4745a) | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.gui ≥5.15.1, ABI:global.main ≥2.0.3, ABI:instance.screensaver ≥2.2.0 |
| `screensaver.microcosm.biof` | 22.0.7 | — | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.gui ≥5.15.1, ABI:global.main ≥2.0.3, ABI:instance.screensaver ≥2.2.0 |
| `screensaver.pingpong` | 22.0.6 | [Piers](https://github.com/xbmc/screensaver.pingpong/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/34b0dbb3d5483992dfa282f4ee57a0c9fe85d63c) | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.gui ≥5.15.1, ABI:global.main ≥2.0.3, ABI:instance.screensaver ≥2.2.0 |
| `screensaver.pyro` | 22.0.6 | [Piers](https://github.com/xbmc/screensaver.pyro/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/80f989f2fe1989e4b2ced01283d0f523aedf7e1f) | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.gui ≥5.15.1, ABI:global.main ≥2.0.3, ABI:instance.screensaver ≥2.2.0 |
| `screensaver.rsxs.busyspheres` | 22.0.7 | — | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.gui ≥5.15.1, ABI:global.main ≥2.0.3, ABI:instance.screensaver ≥2.2.0 |
| `screensaver.rsxs.colorfire` | 22.0.7 | — | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.gui ≥5.15.1, ABI:global.main ≥2.0.3, ABI:instance.screensaver ≥2.2.0 |
| `screensaver.rsxs.cyclone` | 22.0.7 | — | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.gui ≥5.15.1, ABI:global.main ≥2.0.3, ABI:instance.screensaver ≥2.2.0 |
| `screensaver.rsxs.drempels` | 22.0.7 | — | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.general ≥1.0.5, ABI:global.gui ≥5.15.1, ABI:global.main ≥2.0.3, ABI:instance.screensaver ≥2.2.0 |
| `screensaver.rsxs.euphoria` | 22.0.7 | — | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.gui ≥5.15.1, ABI:global.main ≥2.0.3, ABI:instance.screensaver ≥2.2.0 |
| `screensaver.rsxs.feedback` | 22.0.7 | — | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.gui ≥5.15.1, ABI:global.main ≥2.0.3, ABI:instance.screensaver ≥2.2.0 |
| `screensaver.rsxs.fieldlines` | 22.0.7 | — | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.gui ≥5.15.1, ABI:global.main ≥2.0.3, ABI:instance.screensaver ≥2.2.0 |
| `screensaver.rsxs.flocks` | 22.0.7 | — | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.gui ≥5.15.1, ABI:global.main ≥2.0.3, ABI:instance.screensaver ≥2.2.0 |
| `screensaver.rsxs.flux` | 22.0.7 | — | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.gui ≥5.15.1, ABI:global.main ≥2.0.3, ABI:instance.screensaver ≥2.2.0 |
| `screensaver.rsxs.helios` | 22.0.7 | — | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.gui ≥5.15.1, ABI:global.main ≥2.0.3, ABI:instance.screensaver ≥2.2.0 |
| `screensaver.rsxs.hufosmoke` | 22.0.7 | — | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.gui ≥5.15.1, ABI:global.main ≥2.0.3, ABI:instance.screensaver ≥2.2.0 |
| `screensaver.rsxs.hufotunnel` | 22.0.7 | — | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.gui ≥5.15.1, ABI:global.main ≥2.0.3, ABI:instance.screensaver ≥2.2.0 |
| `screensaver.rsxs.hyperspace` | 22.0.7 | — | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.gui ≥5.15.1, ABI:global.main ≥2.0.3, ABI:instance.screensaver ≥2.2.0 |
| `screensaver.rsxs.lattice` | 22.0.7 | — | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.gui ≥5.15.1, ABI:global.main ≥2.0.3, ABI:instance.screensaver ≥2.2.0 |
| `screensaver.rsxs.lorenz` | 22.0.7 | — | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.gui ≥5.15.1, ABI:global.main ≥2.0.3, ABI:instance.screensaver ≥2.2.0 |
| `screensaver.rsxs.matrixview` | 22.0.7 | — | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.gui ≥5.15.1, ABI:global.main ≥2.0.3, ABI:instance.screensaver ≥2.2.0 |
| `screensaver.rsxs.plasma` | 22.0.7 | — | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.gui ≥5.15.1, ABI:global.main ≥2.0.3, ABI:instance.screensaver ≥2.2.0 |
| `screensaver.rsxs.skyrocket` | 22.0.7 | — | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.gui ≥5.15.1, ABI:global.main ≥2.0.3, ABI:instance.screensaver ≥2.2.0 |
| `screensaver.rsxs.solarwinds` | 22.0.7 | — | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.gui ≥5.15.1, ABI:global.main ≥2.0.3, ABI:instance.screensaver ≥2.2.0 |
| `screensaver.rsxs.spirographx` | 22.0.7 | — | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.gui ≥5.15.1, ABI:global.main ≥2.0.3, ABI:instance.screensaver ≥2.2.0 |
| `screensaver.rsxs.sundancer2` | 22.0.7 | — | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.gui ≥5.15.1, ABI:global.main ≥2.0.3, ABI:instance.screensaver ≥2.2.0 |
| `screensaver.shadertoy` | 22.0.5 | [Piers](https://github.com/xbmc/screensaver.shadertoy/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/f823b4c5625382c0ff37f3f0eeb0faae8c3c7afc) | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.general ≥1.0.5, ABI:global.gui ≥5.15.1, ABI:global.main ≥2.0.3, ABI:instance.screensaver ≥2.2.0 |
| `screensaver.stars` | 22.0.5 | [Piers](https://github.com/xbmc/screensaver.stars/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/ff58a222a33ad9a2cd5de28da1ac551e0a48cde9) | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.gui ≥5.15.1, ABI:global.main ≥2.0.3, ABI:instance.screensaver ≥2.2.0 |
| `screensavers.rsxs` | — (recette seule) | [Piers](https://github.com/xbmc/screensavers.rsxs/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/58c41abe57ec8e628cd7ebfc34e8b1720e90af2e) | ⚫ Agrégateur de build à inventorier ; Agrégateur de compilation, pas un ID installable vu dans le miroir ; ses 22 sorties figurent séparément (21 rsxs.*, microcosm.biof).<br>Imports : indisponibles dans l’index distribué. |

## 📁 Systèmes de fichiers virtuels (5 distribués + 1 recette(s) seules)

| ID | Version(s) distribuée(s) | Recette officielle / source | État Orbis et imports déclarés |
|---|---|---|---|
| `vfs.libarchive` | 22.0.3 | [Piers](https://github.com/xbmc/vfs.libarchive/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/d9e3ba2b2d42878761c9eae007b1548e46036114) | 🔵 Intégré statique 22.0.3-Piers ; [Kodi #818](https://github.com/Nabouna32/Kodi-PS4/pull/818) · ⚪<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.general ≥1.0.5, ABI:global.main ≥2.0.3, ABI:instance.vfs ≥3.0.1 |
| `vfs.pdf` | 22.0.3 | [Piers](https://github.com/xbmc/vfs.pdf/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/5d21fa4206f975a5f0697c8b6d83fb1c7f6e3739) | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.general ≥1.0.6, ABI:global.main ≥2.0.4, ABI:instance.vfs ≥3.0.1 |
| `vfs.rar` | 22.0.6 | [Piers](https://github.com/xbmc/vfs.rar/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/b9d12f507be53772c8b39846b71488e83a84f104) | ⚪ À inventorier ; Support autonome RAR non qualifié ; étudier les licences avant portage.<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.general ≥1.0.6, ABI:global.gui ≥5.15.1, ABI:global.main ≥2.0.4, ABI:instance.vfs ≥3.0.1 |
| `vfs.sacd` | 20.1.0 | — | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.7, ABI:global.general ≥1.0.5, ABI:global.main ≥2.0.0, ABI:instance.vfs ≥3.0.1 |
| `vfs.sftp` | 22.0.6 | [Piers](https://github.com/xbmc/vfs.sftp/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/25446ab7fd5cf02467c5d8644f05a073da123d93) | 🟡 À porter ; recette Piers libssh 0.12.2, Kit #476 à requalifier c9/FD #357 ; known_hosts explicite, pas de TOFU ni secret URL. #469 libssh2 distinct.<br>Imports : ABI:global.general ≥1.0.5, ABI:global.main ≥2.0.3, ABI:instance.vfs ≥3.0.1 |
| `vfs.smb2` | — (recette seule) | [Piers](https://github.com/xbmc/vfs.smb2/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/4b5d5a29f7cd838668465abf8a17bf0f5c40cbef) | 🔵 Intégré statique 22.0.0-Piers ; [Kodi #713](https://github.com/Nabouna32/Kodi-PS4/pull/713) · ⚪<br>Imports : indisponibles dans l’index distribué. |

## 🎵 Visualisations (12 distribués)

| ID | Version(s) distribuée(s) | Recette officielle / source | État Orbis et imports déclarés |
|---|---|---|---|
| `visualization.fishbmc` | 22.1.2 | [Piers](https://github.com/xbmc/visualization.fishbmc/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/62227a65ab800f6941896eeae6f50dd1b8cc2c63) | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.general ≥1.0.5, ABI:global.gui ≥5.15.1, ABI:global.main ≥2.0.3, ABI:instance.visualization ≥5.0.0 |
| `visualization.goom` | 22.1.2 | [Piers](https://github.com/xbmc/visualization.goom/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/bc6dd4693dce34ca0cb57b3de3a2b4b053b82f5c) | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.general ≥1.0.5, ABI:global.gui ≥5.15.1, ABI:global.main ≥2.0.3, ABI:instance.visualization ≥5.0.0 |
| `visualization.matrix` | 22.1.1 | [Piers](https://github.com/xbmc/visualization.matrix/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/8e2e06e09595a693796e4154a4777cdf71e1e49f) | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.general ≥1.0.5, ABI:global.gui ≥5.15.1, ABI:global.main ≥2.0.3, ABI:instance.visualization ≥5.0.0 |
| `visualization.milkdrop` | 22.1.0 | [Piers](https://github.com/xbmc/visualization.milkdrop/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/71274b87be1d4c35b2b32999dcfd4fc5b529836e) | ⚪ À inventorier<br>Imports : ABI:global.main ≥2.0.3, ABI:instance.visualization ≥5.0.0 |
| `visualization.milkdrop2` | 22.1.0 | [Piers](https://github.com/xbmc/visualization.milkdrop2/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/b561d287f190bfb871b1018998e8ef31692b2b87) | ⚪ À inventorier<br>Imports : ABI:global.main ≥2.0.3, ABI:instance.visualization ≥5.0.0 |
| `visualization.pictureit` | 22.1.1 | [Piers](https://github.com/xbmc/visualization.pictureit/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/6d5d3c49a27763109005b1a9cb8a7276c399e438) | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.gui ≥5.15.1, ABI:global.main ≥2.0.3, ABI:instance.visualization ≥5.0.0 |
| `visualization.projectm` | 22.1.0, 22.3.3 | [Piers](https://github.com/xbmc/visualization.projectm/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/aae479cd9402849ce181dc0348ee0fead8ba0cdf) | ⚪ À inventorier<br>Imports : ABI:global.gui ≥5.15.1, ABI:global.main ≥2.0.3, ABI:global.main ≥2.0.4, ABI:instance.visualization ≥5.0.0 |
| `visualization.shadertoy` | 22.1.2 | [Piers](https://github.com/xbmc/visualization.shadertoy/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/138e7fe447a44071d39bf3e5abbdbf5e91f29ad3) | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.general ≥1.0.6, ABI:global.gui ≥5.15.1, ABI:global.main ≥2.0.4, ABI:global.tools ≥1.0.4, ABI:instance.visualization ≥5.0.0 |
| `visualization.spectrum` | 22.1.1 | [Piers](https://github.com/xbmc/visualization.spectrum/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/ab7ebd0c240b3f9f0541745f0dc3228c4ca022e6) | 🔵 Intégré statique 22.1.0-Piers ; [Kodi #822](https://github.com/Nabouna32/Kodi-PS4/pull/822) · ⚪ ; Version distribuée 22.1.1 différente du port 22.1.0 (mise à jour distincte).<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.gui ≥5.15.1, ABI:global.main ≥2.0.3, ABI:instance.visualization ≥5.0.0 |
| `visualization.starburst` | 22.1.1 | [Piers](https://github.com/xbmc/visualization.starburst/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/00eb36bd8cf0fab818179ead47693076674a9543) | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.gui ≥5.15.1, ABI:global.main ≥2.0.3, ABI:instance.visualization ≥5.0.0 |
| `visualization.vortex` | 2.0.3 | — | ⚪ À inventorier<br>Imports : ABI:global.main ≥1.0.14, ABI:instance.visualization ≥2.0.1 |
| `visualization.waveform` | 22.1.1 | [Piers](https://github.com/xbmc/visualization.waveform/tree/Piers) · [recette](https://api.github.com/repos/xbmc/repo-binary-addons/git/blobs/404cc5b137398a39f2c2090269e0a8ac1e6c8451) | ⚪ À inventorier<br>Imports : ABI:global.filesystem ≥1.1.11, ABI:global.gui ≥5.15.1, ABI:global.main ≥2.0.3, ABI:instance.visualization ≥5.0.0 |
