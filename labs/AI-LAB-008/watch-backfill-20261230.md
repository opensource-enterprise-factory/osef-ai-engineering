# AI-LAB-008 — Bench local Inkling 2 Mini / Olala mini — extension WATCH du 30 décembre 2026

Issue canonique : [#12](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/12). Priorité proposée : **P1**. Charge : **7 jours-personne (JP)** indicatifs nets ; hors attente GPU, avis juridique, fournisseurs et budget. Profils proposés, aucun membre affecté.

**Statut : PROPOSÉ / NOT_RUN — aucune installation, recette, réservation de matériel ni attribution effectuée.** Ce dossier complète l'issue existante sans modifier ses tâches ni ses précédents jalons. Sources de veille : [PR #63](https://github.com/opensource-enterprise-factory/osef-ai-engineering/pull/63), instantané immuable [cb7b100fb912](https://github.com/opensource-enterprise-factory/osef-ai-engineering/commit/cb7b100fb9125812e7bbb5cb548c70776cc811a6). Les fiches sont des reconstitutions partielles ; les preuves et licences des versions exactes restent à valider. La validation éditoriale de #63 et le gate des droits #11 précèdent toute exécution. Pas de nouvelle issue, SKU, contact prospect ni contribution externe.

## Objectif
Qualifier les nouveaux modèles locaux et les moteurs réellement compatibles, en réutilisant le runner de benchmarking déjà prévu. Séparer capacité technique, droits et économie, sans imposer les modèles massifs.

## Architecture proposée
Corpus FR/EN synthétique → runner Python de #12 → adaptateurs locaux (CLI/API, moteur selon support officiel) → évaluation de qualité et télémétrie locale → résultats CSV/rapport. Reprendre les inventaires de portabilité #49, les baselines historiques #12 et les contrôles d'artefacts #15 ; pas de double banc OCR (#48) ou serveur distribué (#42).

## Prérequis et gate
Linux, Git, Python/pytest, CPU 4 vCPU/16 Gio RAM/30 Gio stockage indicatifs pour conception et petits modèles seulement. Inventaire CPU/GPU/driver et capacité mémoire/stockage avant tout téléchargement. Pour modèles MoE/TPU : faisabilité documentaire si capacité, droit ou recettes non établis. Aucun achat ni accès cloud implicite.

## Rattachements et scénarios d'essai
Chaque ligne est un scénario de conception, non exécuté ; vérifier source primaire, date d'annonce distincte de la veille, artefact, révision immuable, licence et droits de données avant GO. Les liens pointent vers les fiches relues de #63, qui contiennent les sources primaires et réserves originales ; aucune affirmation de licence ou de disponibilité nouvelle.

| Fiche WATCH | Sujet | Protocole spécifique |
|---|---|---|
| [20261202-01](https://github.com/opensource-enterprise-factory/osef-ai-engineering/blob/cb7b100fb9125812e7bbb5cb548c70776cc811a6/watch/2026/12/AI-WATCH-20261202-01.md) | Amazon Ergo | Étude droits MaaS via #11/#40 ; si modèle/format autorisés, comparaison de 30 tâches agentiques factices à un petit modèle de référence ; pas de service Bedrock présumé. |
| [20261205-01](https://github.com/opensource-enterprise-factory/osef-ai-engineering/blob/cb7b100fb9125812e7bbb5cb548c70776cc811a6/watch/2026/12/AI-WATCH-20261205-01.md) | Qwen4 | Calculer mémoire totale (poids principaux et PLE), compatibilité moteur, contextes modestes puis extensibles ; comparer qualité FR, p95 et VRAM, pas de promesse 1M. |
| [20261207-03](https://github.com/opensource-enterprise-factory/osef-ai-engineering/blob/cb7b100fb9125812e7bbb5cb548c70776cc811a6/watch/2026/12/AI-WATCH-20261207-03.md) | llama.cpp | Comparer uniquement tags confirmés et même modèle/quantification ; trois répétitions après chauffe, CPU/GPU autorisés ; #49 conserve matrice de portabilité, réutiliser les mesures du 27. |
| [20261215-03](https://github.com/opensource-enterprise-factory/osef-ai-engineering/blob/cb7b100fb9125812e7bbb5cb548c70776cc811a6/watch/2026/12/AI-WATCH-20261215-03.md) | DeepSeek V4.1 Flash 1214 | Comparer à révision antérieure autorisée, budget temps/tokens et capacité d'arrêt sur tâches factices ; MIT déclarée, SHA à confirmer. |
| [20261216-02](https://github.com/opensource-enterprise-factory/osef-ai-engineering/blob/cb7b100fb9125812e7bbb5cb548c70776cc811a6/watch/2026/12/AI-WATCH-20261216-02.md) | Nemotron Decision | Comparer modèle décisionnel à règles et baseline généraliste sur classifications FR/EN avec abstention ; méthodologie #41 (calibration, F1 macro), sans automatiser décision sensible. |
| [20261218-01](https://github.com/opensource-enterprise-factory/osef-ai-engineering/blob/cb7b100fb9125812e7bbb5cb548c70776cc811a6/watch/2026/12/AI-WATCH-20261218-01.md) | Mistral 5 Nano/Flash | Étude distincte par variante, droits Ecosystem Open-Weight personnalisés, taille et coût ; tests uniquement sur variante compatible et autorisée. |
| [20261219-01](https://github.com/opensource-enterprise-factory/osef-ai-engineering/blob/cb7b100fb9125812e7bbb5cb548c70776cc811a6/watch/2026/12/AI-WATCH-20261219-01.md) | Muse Glimmer | Vérifier guide/transitoire moteur, extraction perceptuelle et tâches de code inertes ; pas d'exécution d'actions externes. |
| [20261220-02](https://github.com/opensource-enterprise-factory/osef-ai-engineering/blob/cb7b100fb9125812e7bbb5cb548c70776cc811a6/watch/2026/12/AI-WATCH-20261220-02.md) | INTELLECT-4 | Comparer tâches récursives simulées sous plafond temps/tokens et nombre d'étapes ; mesurer taux de terminaison et coût par tâche correcte, sinon étude capacité. |
| [20261221-02](https://github.com/opensource-enterprise-factory/osef-ai-engineering/blob/cb7b100fb9125812e7bbb5cb548c70776cc811a6/watch/2026/12/AI-WATCH-20261221-02.md) | Olmo / TPU | Étude documentaire MaxText/TPU et modèle de recherche ; pas de réservation TPU. Rapport portabilité et coût hypothétique sourcé, sans score. |
| [20261222-02](https://github.com/opensource-enterprise-factory/osef-ai-engineering/blob/cb7b100fb9125812e7bbb5cb548c70776cc811a6/watch/2026/12/AI-WATCH-20261222-02.md) | Liquid AI DFlash2 | Comparer draft/off sur même modèle compatible quantifié à paramètres fixes, latence, exactitude, mémoire ; droits personnalisés à vérifier. |

## Backlog technique et charge
Exécution séquentielle après gate sources/licences, validation des seuils et accord sur ressources ; les tâches sont additionnelles, à réconcilier avec l'issue avant allocation.

| Tâche | Travail / dépendance | JP | Profil |
|---|---|---:|---|
| B1 | Inventaire et gate #11, fiches/digests par variante, support réel, plans capacité | 1.5 | ML/Infra + relecteur licences |
| B2 | Après B1 : Corpus 60 tâches synthétiques versionnées, splits, prompts, baseline et runner commun | 1.5 | ML/QA |
| B3 | Après B2 : Adaptateurs conditionnels, tests fonctionnels, arrêt et instrumentation ; n'exécuter que les candidats GO | 2 | ML/Perf |
| B4 | Après B3 : Mesures comparables (3 répétitions), rapport, coût FCFA sur hypothèses sourcées, revue pair | 2 | SRE/ML/QA |
| | Total net proposé | 7 | |

## Critères de validation à approuver
- [ ] 100 % des candidats ont une fiche GO/NO-GO ou NON_TESTÉ motivée ; aucun droit indéterminé en exécution, résultats bruts/version/matériel tracés ; écart de qualité maximal et budget p95 préapprouvés par tâche, F1 macro ≥0,80 sur classification synthétique à valider avant essais ; zéro tâche hors budget sans signal d'arrêt. Aucun chiffre éditeur présenté comme mesure OSEF.
- [ ] Manifeste, sources/version/licence, nomenclature, paramètres et jeu de test versionnés ; scripts et commandes reproductibles, résultats négatifs et limites conservés.
- [ ] Rapport GO/NO-GO relu indépendamment ; aucune revendication production avant recette et validation.

## Livrables et rattachements
Dans le dossier du Lab existant : manifeste, protocole, fixtures synthétiques, tests, mesures brutes si exécutées, runbook/rollback et rapport de décision ; ajouter par PR seulement après vérification des fichiers en place. Ne pas créer de stack concurrente.
- Dépendances / réutilisations : [#11](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/11), [#49](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/49), [#41](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/41), [#40](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/40), [#42](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/42), [#48](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/48), [#15](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/15).
- Meetups existants candidats : [#18](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/18), [#51](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/51), [#43](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/43) ; démonstration seulement après recette, aucun programme modifié.
- Offres existantes candidates : [#24](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/24), [#26](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/26) ; ADVISE audit/faisabilité, BUILD maquette autorisée, OPERATE mesures et contrôles récurrents ; aucune tarification ni engagement.
- Upstream : Préparer uniquement reproductions de compatibilité minimales, tests unitaires et doc de portabilité pour moteurs concernés, après contrôle de tickets existants ; pas d'envoi.
