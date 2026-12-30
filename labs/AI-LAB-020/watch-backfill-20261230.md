# AI-LAB-020 — Ling-3.2-air : évaluation multimodale et faisabilité GPU — extension WATCH du 30 décembre 2026

Issue canonique : [#48](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/48). Priorité proposée : **P1**. Charge : **5.5 jours-personne (JP)** indicatifs nets ; hors attente GPU, avis juridique, fournisseurs et budget. Profils proposés, aucun membre affecté.

**Statut : PROPOSÉ / NOT_RUN — aucune installation, recette, réservation de matériel ni attribution effectuée.** Ce dossier complète l'issue existante sans modifier ses tâches ni ses précédents jalons. Sources de veille : [PR #63](https://github.com/opensource-enterprise-factory/osef-ai-engineering/pull/63), instantané immuable [cb7b100fb912](https://github.com/opensource-enterprise-factory/osef-ai-engineering/commit/cb7b100fb9125812e7bbb5cb548c70776cc811a6). Les fiches sont des reconstitutions partielles ; les preuves et licences des versions exactes restent à valider. La validation éditoriale de #63 et le gate des droits #11 précèdent toute exécution. Pas de nouvelle issue, SKU, contact prospect ni contribution externe.

## Objectif
Étendre le banc multimodal Ling-3.2-air aux deux nouveaux OCR, sans dupliquer les runners #12, VisionPsy2 ni Ling-3.3 du 27. Un seul corpus et comparateur pour OCR/documents.

## Architecture proposée
60 documents FR fictifs → prétraitement local (images, segmentation) → Tesseract baseline et adaptateurs PaddleOCR-VL / DT-OCR réellement compatibles → normalisation champs/tableaux en JSON Schema → évaluateur CER, champs, tableaux, p95 et mémoire → QA humaine et rapport. Interface runner #12, corpus/ACL #14 pour RAG ultérieur.

## Prérequis et gate
Linux, Git, Python, Tesseract et Pillow selon compatibilité et droits, CPU 4 vCPU/16 Gio indicatifs pour baseline, GPU à qualifier avant tout VLM ; code, poids, segmentation et dépendances épinglés ; corpus 60 pages fictives annotées (factures, formulaires, tableaux, entrées dégradées), split fixe.

## Rattachements et scénarios d'essai
Chaque ligne est un scénario de conception, non exécuté ; vérifier source primaire, date d'annonce distincte de la veille, artefact, révision immuable, licence et droits de données avant GO. Les liens pointent vers les fiches relues de #63, qui contiennent les sources primaires et réserves originales ; aucune affirmation de licence ou de disponibilité nouvelle.

| Fiche WATCH | Sujet | Protocole spécifique |
|---|---|---|
| [20261206-02](https://github.com/opensource-enterprise-factory/osef-ai-engineering/blob/cb7b100fb9125812e7bbb5cb548c70776cc811a6/watch/2026/12/AI-WATCH-20261206-02.md) | PaddleOCR-VL-1.8 | Architecture deux étages, qualifier droits exacts pipeline/poids, comparer texte, structure table, champs et p95 sur corpus commun. |
| [20261229-01](https://github.com/opensource-enterprise-factory/osef-ai-engineering/blob/cb7b100fb9125812e7bbb5cb548c70776cc811a6/watch/2026/12/AI-WATCH-20261229-01.md) | DT-OCR-1.0 | Évaluer OCR/document parsing, normaliser sorties, vérifier poids et PP-DocLayoutV4, coût/page correcte et abstention ; pas de score de la carte comme mesure OSEF. |

## Backlog technique et charge
Exécution séquentielle après gate sources/licences, validation des seuils et accord sur ressources ; les tâches sont additionnelles, à réconcilier avec l'issue avant allocation.

| Tâche | Travail / dépendance | JP | Profil |
|---|---|---:|---|
| O1 | Audit licences/digests/compatibilité et capacité, décision GO | 1 | ML/QA |
| O2 | Après O1 : Corpus commun 60 pages et annotations, split et schéma champs/tables | 1.5 | Data/OCR |
| O3 | Après O2 : Baseline + adaptateurs et tests de qualité/performance, seulement si exécutables | 2 | ML/QA |
| O4 | Après O3 : Mesures, revue erreurs, coût et rapport reproducible sans données client | 1 | QA/Data |
| | Total net proposé | 5.5 | |

## Critères de validation à approuver
- [ ] 100 % entrées tracées et résultats bruts conservés ; cibles proposées avant run : ≥95 % JSON valides, ≥90 % exactitude champs, CER/table F1 par catégorie, p95/RAM/VRAM et coût/page correcte ; erreurs et abstention documentées, pas de données client, aucun score si non exécuté.
- [ ] Manifeste, sources/version/licence, nomenclature, paramètres et jeu de test versionnés ; scripts et commandes reproductibles, résultats négatifs et limites conservés.
- [ ] Rapport GO/NO-GO relu indépendamment ; aucune revendication production avant recette et validation.

## Livrables et rattachements
Dans le dossier du Lab existant : manifeste, protocole, fixtures synthétiques, tests, mesures brutes si exécutées, runbook/rollback et rapport de décision ; ajouter par PR seulement après vérification des fichiers en place. Ne pas créer de stack concurrente.
- Dépendances / réutilisations : [#11](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/11), [#12](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/12), [#14](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/14), [#15](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/15).
- Meetups existants candidats : [#18](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/18), [#20](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/20) ; démonstration seulement après recette, aucun programme modifié.
- Offres existantes candidates : [#24](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/24), [#31](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/31), [#23](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/23) ; ADVISE audit/faisabilité, BUILD maquette autorisée, OPERATE mesures et contrôles récurrents ; aucune tarification ni engagement.
- Upstream : Fixtures synthétiques et rapports de parsing/compatibilité reproduits après vérification de tickets PaddleOCR/DT-OCR ; aucune soumission.
