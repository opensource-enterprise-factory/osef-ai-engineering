# AI-LAB-010 — RAG privé sur VM Ubuntu avec données synthétiques — extension WATCH du 30 décembre 2026

Issue canonique : [#14](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/14). Priorité proposée : **P1**. Charge : **6.5 jours-personne (JP)** indicatifs nets ; hors attente GPU, avis juridique, fournisseurs et budget. Profils proposés, aucun membre affecté.

**Statut : PROPOSÉ / NOT_RUN — aucune installation, recette, réservation de matériel ni attribution effectuée.** Ce dossier complète l'issue existante sans modifier ses tâches ni ses précédents jalons. Sources de veille : [PR #63](https://github.com/opensource-enterprise-factory/osef-ai-engineering/pull/63), instantané immuable [cb7b100fb912](https://github.com/opensource-enterprise-factory/osef-ai-engineering/commit/cb7b100fb9125812e7bbb5cb548c70776cc811a6). Les fiches sont des reconstitutions partielles ; les preuves et licences des versions exactes restent à valider. La validation éditoriale de #63 et le gate des droits #11 précèdent toute exécution. Pas de nouvelle issue, SKU, contact prospect ni contribution externe.

## Objectif
Étendre le RAG privé existant aux agents de recherche, aux embeddings multilingues et multimodaux, avec droits de corpus, ACL pré-retrieval et abstention. Conserver jalons lexicaux et GraphRAG #53, extension communautaire du 4 décembre.

## Architecture proposée
Données synthétiques versionnées → contrôle de provenance + normalisation Unicode → lexique baseline et adaptateur embeddings autorisé → index existant partitionné + ACL avant retrieval → génération locale facultative → citations, abstention, évaluation par langue/modalité. Agents en mocks et appels externes désactivés par défaut.

## Prérequis et gate
VM Ubuntu 4 vCPU/8–16 Gio indicatifs pour lexical/maquette, Git, Python, stockage local, annotateurs/locuteurs sous mandat si données réelles ; utiliser le corpus ACL existant, pas de patient ni identifiant réel ; modèles et droits d'usage vérifiés avant test.

## Rattachements et scénarios d'essai
Chaque ligne est un scénario de conception, non exécuté ; vérifier source primaire, date d'annonce distincte de la veille, artefact, révision immuable, licence et droits de données avant GO. Les liens pointent vers les fiches relues de #63, qui contiennent les sources primaires et réserves originales ; aucune affirmation de licence ou de disponibilité nouvelle.

| Fiche WATCH | Sujet | Protocole spécifique |
|---|---|---|
| [20261202-02](https://github.com/opensource-enterprise-factory/osef-ai-engineering/blob/cb7b100fb9125812e7bbb5cb548c70776cc811a6/watch/2026/12/AI-WATCH-20261202-02.md) | DR Tulu 2 | Recherche multi-étapes sur sources locales fictives, comparaison à recherche simple, citations, temps, coût, abstention. |
| [20261205-03](https://github.com/opensource-enterprise-factory/osef-ai-engineering/blob/cb7b100fb9125812e7bbb5cb548c70776cc811a6/watch/2026/12/AI-WATCH-20261205-03.md) | EmbeddingNandi | Comparer lexical et embeddings 150M/450M si autorisés et compatibles ; par langue et diacritiques, ne pas présumer couverture africaine. |
| [20261207-01](https://github.com/opensource-enterprise-factory/osef-ai-engineering/blob/cb7b100fb9125812e7bbb5cb548c70776cc811a6/watch/2026/12/AI-WATCH-20261207-01.md) | SAIL Masakhane | Cartographier besoins, jeu de données autorisé et partage de ressources ; étude interne, pas d'enquête réelle ni partenariat. |
| [20261216-01](https://github.com/opensource-enterprise-factory/osef-ai-engineering/blob/cb7b100fb9125812e7bbb5cb548c70776cc811a6/watch/2026/12/AI-WATCH-20261216-01.md) | Indaba datasets | Inventorier éligibilité, provenance, droits et consentement pour chaque corpus ; pas de soumission. |
| [20261217-01](https://github.com/opensource-enterprise-factory/osef-ai-engineering/blob/cb7b100fb9125812e7bbb5cb548c70776cc811a6/watch/2026/12/AI-WATCH-20261217-01.md) | BharatGen | Distinguer artefact 1.4B et appellation commerciale ; mesurer uniquement langues annotées autorisées, pas de transfert présumé vers langues africaines. |
| [20261218-03](https://github.com/opensource-enterprise-factory/osef-ai-engineering/blob/cb7b100fb9125812e7bbb5cb548c70776cc811a6/watch/2026/12/AI-WATCH-20261218-03.md) | EmbeddingGemma Biomed | Étude Health AI Developer Foundations et maquette de retrieval sur descriptions/illustrations fictives non cliniques ; aucun diagnostic. |
| [20261219-03](https://github.com/opensource-enterprise-factory/osef-ai-engineering/blob/cb7b100fb9125812e7bbb5cb548c70776cc811a6/watch/2026/12/AI-WATCH-20261219-03.md) | Hydra 1 Flash | Comparer protocole de recherche multi-agents via adaptateur fictif, aucune API réelle sans droits, traitement et budget approuvés ; pas de poids ouverts présumés. |
| [20261222-03](https://github.com/opensource-enterprise-factory/osef-ai-engineering/blob/cb7b100fb9125812e7bbb5cb548c70776cc811a6/watch/2026/12/AI-WATCH-20261222-03.md) | Jina Omni | CC-BY-NC-4.0 déclarée : bloquer usage commercial, étude de droits d'abord ; si autorisé, corpus texte/images/audio fictifs et recall par modalité. |

## Backlog technique et charge
Exécution séquentielle après gate sources/licences, validation des seuils et accord sur ressources ; les tâches sont additionnelles, à réconcilier avec l'issue avant allocation.

| Tâche | Travail / dépendance | JP | Profil |
|---|---|---:|---|
| R1 | Inventaire des droits, fiches datasets et-split, compatibilité des candidats | 1.5 | Data + licences |
| R2 | Après R1 : Étendre corpus et annotations (60 questions, langues/modalités selon ressources, refus et sans réponse) | 1.5 | NLP/Data |
| R3 | Après R2 : Adaptateurs et recherche multi-étapes simulée, ACL/citations et tests de révocation | 2 | ML/DevSecOps |
| R4 | Après R3 : Mesures et revue humaine, rapport comparatif et limites, documentation FR | 1.5 | QA + locuteur autorisé |
| | Total net proposé | 6.5 | |

## Critères de validation à approuver
- [ ] 100 % des citations vérifiables et refus ACL attendus ; recall@5 ≥0,80 cible proposée à valider par sous-ensemble, nDCG@10 et taux d'abstention documentés, métriques par langue/modalité et p95/coût ; aucune donnée réelle, aucun diagnostic, aucune API externe sans GO ; blocage pour droits non établis.
- [ ] Manifeste, sources/version/licence, nomenclature, paramètres et jeu de test versionnés ; scripts et commandes reproductibles, résultats négatifs et limites conservés.
- [ ] Rapport GO/NO-GO relu indépendamment ; aucune revendication production avant recette et validation.

## Livrables et rattachements
Dans le dossier du Lab existant : manifeste, protocole, fixtures synthétiques, tests, mesures brutes si exécutées, runbook/rollback et rapport de décision ; ajouter par PR seulement après vérification des fichiers en place. Ne pas créer de stack concurrente.
- Dépendances / réutilisations : [#11](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/11), [#15](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/15), [#53](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/53), [#48](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/48).
- Meetups existants candidats : [#20](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/20), [#54](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/54), [#28](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/28) ; démonstration seulement après recette, aucun programme modifié.
- Offres existantes candidates : [#23](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/23), [#24](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/24), [#31](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/31) ; ADVISE audit/faisabilité, BUILD maquette autorisée, OPERATE mesures et contrôles récurrents ; aucune tarification ni engagement.
- Upstream : Fixtures et grilles d'évaluation synthétiques multilingues, documentation d'accessibilité et provenance ; vérifier issues et droits avant proposition upstream.
