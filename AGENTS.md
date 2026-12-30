# Règles du dépôt

- Un checkout, aucun worktree supplémentaire ; pas de binaire de build, cache ou secret dans Git.
- Une issue, une branche, une PR par lot ; vérifier les tests avant fusion squash. Aucun push direct sur main. Le ruleset impose le check `check`, interdit les force-push et la suppression de main ; aucune approbation manuelle n'est requise.
- Utiliser l'adresse GitHub noreply pour les commits **et** les fusions squash (`gh pr merge --squash --author-email 192147445+Nabouna32@users.noreply.github.com`). Ne jamais pousser d'ancien historique privé.
- Épingler les actions GitHub à un SHA complet ; CI GitHub-hosted standard, permissions de lecture, aucun runner privé, aucune dépense ni secret ajouté.
- Sources, licences et versions exactes ; conserver le comportement officiel Kodi et séparer les canaux ABI incompatibles.
- Les dépendances génériques sont fournies par PS4-Kit, les adaptations moteur par Kodi-PS4.
- Aucun catalogue publié ni module annoncé fonctionnel sans qualification explicite sur console. Pas de contournement de protections. Les tests hôte ne valent pas validation matérielle.
- Mettre à jour README et manifestes de canaux dans la même PR ; ne conserver qu'une source canonique pour chaque information.
- Valider avec `python3 scripts/channels.py check` et `python3 -m unittest discover -s tests -v`.
