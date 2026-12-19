# TODO : `desktop-icone` (fork de Desktop Icons NG)

Relecture du 14/12/2026, limitée au paquet et aux changements Arrera. Le code amont n'a pas été audité.

## 🟠 Important
- [ ] **Se demander si le fork est nécessaire** : les changements propres à Arrera sont minimes. Les proposer à l'amont, ou livrer l'extension d'origine avec un petit patch, éviterait de suivre chaque version de GNOME.
- [ ] Si le fork reste : ajouter le dépôt amont comme `upstream`, noter la version de départ, et garder les changements Arrera dans des commits séparés.
- [ ] Le schéma GSettings et le domaine de traduction s'appellent encore `ding` : conflit possible si l'extension d'origine est installée. Renommer ou ajouter `Conflicts:`.
- [ ] `Requires: gnome-shell-extension-forge` semble inutile : à retirer.

## 🟡 Qualité
- [ ] Ne plus versionner `schemas/gschemas.compiled`.
- [ ] Retirer du RPM le profil AppArmor (Fedora utilise SELinux), ainsi que `debian/` et `ubuntu_install.sh` s'ils ne servent pas.
- [ ] `metadata.json` : l'URL doit pointer vers le dépôt Arrera, en citant l'auteur d'origine.
