# AI-LAB-017 — vLLM : étude et benchmark conditionnel du serving multimodal désagrégé — extension WATCH du 30 décembre 2026

Issue canonique : [#42](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/42). Priorité proposée : **P2**. Charge : **5.5 jours-personne (JP)** indicatifs nets ; hors attente GPU, avis juridique, fournisseurs et budget. Profils proposés, aucun membre affecté.

**Statut : PROPOSÉ / NOT_RUN — aucune installation, recette, réservation de matériel ni attribution effectuée.** Ce dossier complète l'issue existante sans modifier ses tâches ni ses précédents jalons. Sources de veille : [PR #63](https://github.com/opensource-enterprise-factory/osef-ai-engineering/pull/63), instantané immuable [cb7b100fb912](https://github.com/opensource-enterprise-factory/osef-ai-engineering/commit/cb7b100fb9125812e7bbb5cb548c70776cc811a6). Les fiches sont des reconstitutions partielles ; les preuves et licences des versions exactes restent à valider. La validation éditoriale de #63 et le gate des droits #11 précèdent toute exécution. Pas de nouvelle issue, SKU, contact prospect ni contribution externe.

## Objectif
Qualifier le serving distribué et routage hybride sans présumer les performances AMD ni transformer une RFC ou un signal historique en fonctionnalité disponible. Protocole partagé avec #12 et #49.

## Architecture proposée
Client de charge synthétique → routeur de politiques (mocks par défaut, local prioritaire) → endpoints privés monolithiques et conditionnellement encode/prefill/decode vLLM/SGLang → collecteur de métriques et journaux expurgés → comparateur, coût et rollback. Contrôles #15 sur réseau et poids.

## Prérequis et gate
Linux, Python, Git ; poste 4 vCPU/8 Gio pour design/mocks ; GPU et réseau inter-nœuds à inventorier et approuver, aucune réservation ; même modèle autorisé, mêmes prompts, paramétrage, budget et règles ; valider tags, drivers, SHA, licence et support RFC.

## Rattachements et scénarios d'essai
Chaque ligne est un scénario de conception, non exécuté ; vérifier source primaire, date d'annonce distincte de la veille, artefact, révision immuable, licence et droits de données avant GO. Les liens pointent vers les fiches relues de #63, qui contiennent les sources primaires et réserves originales ; aucune affirmation de licence ou de disponibilité nouvelle.

| Fiche WATCH | Sujet | Protocole spécifique |
|---|---|---|
| [20261217-02](https://github.com/opensource-enterprise-factory/osef-ai-engineering/blob/cb7b100fb9125812e7bbb5cb548c70776cc811a6/watch/2026/12/AI-WATCH-20261217-02.md) | vLLM AMD MI355X | Lire protocole mainteneur et capacité KV ; inventaire AMD réel, comparaison monolithique/désagrégée seulement si support et matériel ; aucune généralisation des chiffres éditeur. |
| [20261222-01](https://github.com/opensource-enterprise-factory/osef-ai-engineering/blob/cb7b100fb9125812e7bbb5cb548c70776cc811a6/watch/2026/12/AI-WATCH-20261222-01.md) | Semantic Router | Date de nouveauté non confirmée : routes factices locale/externe, règles par classe de données, fallback, p95, exactitude et coût ; egress bloqué sans autorisation. |
| [20261228-03](https://github.com/opensource-enterprise-factory/osef-ai-engineering/blob/cb7b100fb9125812e7bbb5cb548c70776cc811a6/watch/2026/12/AI-WATCH-20261228-03.md) | vLLM 0.36.0 / SGLang 1.0.0 | Signal canonique du 25–26 et 7/12 ; version/tag, licence immuable, compatibilité et rollback ; mêmes charges et modèle autorisé, comparer uniquement métriques compatibles. |

## Backlog technique et charge
Exécution séquentielle après gate sources/licences, validation des seuils et accord sur ressources ; les tâches sont additionnelles, à réconcilier avec l'issue avant allocation.

| Tâche | Travail / dépendance | JP | Profil |
|---|---|---:|---|
| D1 | Matrice moteur/RFC/version/driver, budget matériel et GO #11/#15 | 1 | Infra/ML |
| D2 | Après D1 : Architecture, mocks politiques et matrice baseline, corpus/paramètres communs #12 | 1.5 | Platform/SRE |
| D3 | Après D2 : Recette conditionnelle et instrumentation TTFT, p95, tokens/s, VRAM/réseau, erreurs | 2 | Perf/SRE |
| D4 | Après D3 : Rapport comparatif, rollback sûr, revue indépendante ; statut NON_TESTÉ si absence GPU | 1 | Architecte/QA |
| | Total net proposé | 5.5 | |

## Critères de validation à approuver
- [ ] 100 % routes sensibles interdites par défaut, pas de données transférées hors périmètre ; métriques brutes après chauffe et 3 répétitions, TTFT/p95/débit/coût, seuils de régression approuvés avant test ; distinction architecture proposée/RFC et résultat mesuré ; rollback et limites documentés.
- [ ] Manifeste, sources/version/licence, nomenclature, paramètres et jeu de test versionnés ; scripts et commandes reproductibles, résultats négatifs et limites conservés.
- [ ] Rapport GO/NO-GO relu indépendamment ; aucune revendication production avant recette et validation.

## Livrables et rattachements
Dans le dossier du Lab existant : manifeste, protocole, fixtures synthétiques, tests, mesures brutes si exécutées, runbook/rollback et rapport de décision ; ajouter par PR seulement après vérification des fichiers en place. Ne pas créer de stack concurrente.
- Dépendances / réutilisations : [#11](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/11), [#12](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/12), [#15](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/15), [#49](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/49), [#16](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/16).
- Meetups existants candidats : [#44](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/44), [#51](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/51), [#18](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/18) ; démonstration seulement après recette, aucun programme modifié.
- Offres existantes candidates : [#24](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/24), [#26](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/26) ; ADVISE audit/faisabilité, BUILD maquette autorisée, OPERATE mesures et contrôles récurrents ; aucune tarification ni engagement.
- Upstream : Documentation reproductions minimales des compatibilités et métriques, tickets vLLM/SGLang seulement après contrôle des doublons ; aucune soumission.
