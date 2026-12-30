# AI-LAB-018 — MCP Atlassian : audit permissions, sessions et correctifs — extension WATCH du 30 décembre 2026

Issue canonique : [#46](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/46). Priorité proposée : **P1**. Charge : **6 jours-personne (JP)** indicatifs nets ; hors attente GPU, avis juridique, fournisseurs et budget. Profils proposés, aucun membre affecté.

**Statut : PROPOSÉ / NOT_RUN — aucune installation, recette, réservation de matériel ni attribution effectuée.** Ce dossier complète l'issue existante sans modifier ses tâches ni ses précédents jalons. Sources de veille : [PR #63](https://github.com/opensource-enterprise-factory/osef-ai-engineering/pull/63), instantané immuable [cb7b100fb912](https://github.com/opensource-enterprise-factory/osef-ai-engineering/commit/cb7b100fb9125812e7bbb5cb548c70776cc811a6). Les fiches sont des reconstitutions partielles ; les preuves et licences des versions exactes restent à valider. La validation éditoriale de #63 et le gate des droits #11 précèdent toute exécution. Pas de nouvelle issue, SKU, contact prospect ni contribution externe.

## Objectif
Étendre le référentiel MCP existant (Atlassian et serveurs de référence) aux connecteurs et transports de la veille, en mutualisant inventaire et tests d'habilitation avec #15 ; ne pas prétendre corriger les composants non confirmés.

## Architecture proposée
Client MCP factice → adaptateur transport supporté et passerelle privée → connecteurs isolés (dépôts, systèmes, base, mocks Cloud) → ressources fictives A/B → journaux expurgés/CI → registre avis versionné, plan de mise à jour. Pas de connecteur réel ni endpoint tierce partie.

## Prérequis et gate
VM Linux 2–4 vCPU/4–8 Gio indicatifs, Git, conteneurs non privilégiés, Python/Node selon composant ; preuves versions et licences, fixtures factices, accès local seulement, egress bloqué ; simulateur Windows facultatif autorisé. Aucun jeton ou identifiant réel.

## Rattachements et scénarios d'essai
Chaque ligne est un scénario de conception, non exécuté ; vérifier source primaire, date d'annonce distincte de la veille, artefact, révision immuable, licence et droits de données avant GO. Les liens pointent vers les fiches relues de #63, qui contiennent les sources primaires et réserves originales ; aucune affirmation de licence ou de disponibilité nouvelle.

| Fiche WATCH | Sujet | Protocole spécifique |
|---|---|---|
| [20261201-01](https://github.com/opensource-enterprise-factory/osef-ai-engineering/blob/cb7b100fb9125812e7bbb5cb548c70776cc811a6/watch/2026/12/AI-WATCH-20261201-01.md) | WinRM / mcp-ssh-manager | Vérifier avis exact et versions ; mocks identités et commandes autorisées inertes, journal sans secrets ; mcp-ssh-manager correctif mainteneur à confirmer. |
| [20261202-03](https://github.com/opensource-enterprise-factory/osef-ai-engineering/blob/cb7b100fb9125812e7bbb5cb548c70776cc811a6/watch/2026/12/AI-WATCH-20261202-03.md) | Codebase Memory MCP | Inventorier CVE une par une, ensemble partiel du rapport ; contrôle de formats bénins et gestion d'erreurs sur version approuvée, pas de démonstration d'exploitation. |
| [20261206-01](https://github.com/opensource-enterprise-factory/osef-ai-engineering/blob/cb7b100fb9125812e7bbb5cb548c70776cc811a6/watch/2026/12/AI-WATCH-20261206-01.md) | MCP reference servers | Réutiliser recette 28/11 ; droits dépôts/volumes factices, isolation et patch/rollback sûr, avis et tags précis à confirmer. |
| [20261215-01](https://github.com/opensource-enterprise-factory/osef-ai-engineering/blob/cb7b100fb9125812e7bbb5cb548c70776cc811a6/watch/2026/12/AI-WATCH-20261215-01.md) | Google MCP Toolbox | Autorisation par rôle sur base factice, absence d'accès hors périmètre ; vérifier release/commit et distinguer Google Cloud CLI. |
| [20261217-03](https://github.com/opensource-enterprise-factory/osef-ai-engineering/blob/cb7b100fb9125812e7bbb5cb548c70776cc811a6/watch/2026/12/AI-WATCH-20261217-03.md) | Google Cloud CLI remote MCP | Étude portée service distant et remédiation ; tests sur mocks de politique réseau seulement, aucune interaction avec service tiers. |
| [20261228-01](https://github.com/opensource-enterprise-factory/osef-ai-engineering/blob/cb7b100fb9125812e7bbb5cb548c70776cc811a6/watch/2026/12/AI-WATCH-20261228-01.md) | OpenCOOP | Simulation des clients authentifiés/non authentifiés en transport MCP privé, refus et régression positive. Vérifier présence du correctif version 1.15.0 et licence. |

## Backlog technique et charge
Exécution séquentielle après gate sources/licences, validation des seuils et accord sur ressources ; les tâches sont additionnelles, à réconcilier avec l'issue avant allocation.

| Tâche | Travail / dépendance | JP | Profil |
|---|---|---:|---|
| M1 | Matrice produit/avis/versions/patch/droits, vérifier chevauchement 28/11 | 1.5 | Security/veille |
| M2 | Après M1 : Fixture A/B et adaptateurs de mocks, politiques auth et session, CI locale | 1.5 | DevSecOps |
| M3 | Après M2 : Recette positive/négative des 6 scénarios, contrôles de logs sans secrets sur versions sûres | 2 | QA/Security |
| M4 | Après M3 : Plan de correctifs, rollback vers version sûre, dossier preuves et revue indépendante | 1 | SRE |
| | Total net proposé | 6 | |

## Critères de validation à approuver
- [ ] 100 % des tests autorisé/refusé prévus passent, aucune fuite intersession, aucun marqueur fictif dans logs non autorisés ; avis et versions exacts ou statut non confirmé bloquant, aucun test de tiers, preuve de reproduction.
- [ ] Manifeste, sources/version/licence, nomenclature, paramètres et jeu de test versionnés ; scripts et commandes reproductibles, résultats négatifs et limites conservés.
- [ ] Rapport GO/NO-GO relu indépendamment ; aucune revendication production avant recette et validation.

## Livrables et rattachements
Dans le dossier du Lab existant : manifeste, protocole, fixtures synthétiques, tests, mesures brutes si exécutées, runbook/rollback et rapport de décision ; ajouter par PR seulement après vérification des fichiers en place. Ne pas créer de stack concurrente.
- Dépendances / réutilisations : [#11](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/11), [#15](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/15), [#39](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/39).
- Meetups existants candidats : [#21](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/21) ; démonstration seulement après recette, aucun programme modifié.
- Offres existantes candidates : [#26](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/26) ; ADVISE audit/faisabilité, BUILD maquette autorisée, OPERATE mesures et contrôles récurrents ; aucune tarification ni engagement.
- Upstream : Tests d'autorisations bénins et doc de durcissement après déduplication upstream ; divulgation responsable le cas échéant ; aucune soumission.
