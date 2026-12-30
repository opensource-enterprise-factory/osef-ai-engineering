# Labs OSEF AI
| ID | Objectif | État |
|---|---|---|
| AI-001 | Open Weights, Open Code, Open Data, OSAID | À réaliser |
| AI-002 | Serving / benchmark CPU-GPU | À réaliser |
| AI-003 | Data pipeline RAG reproductible | À réaliser |
| AI-004 | Observabilité LLMOps et rollback | À réaliser |
| AI-005 | Sécurité et accès | À réaliser |
| AI-006 | Coût de revient et modèle économique | À réaliser |

Chaque lab doit fournir : objectifs, prérequis matériels, versions, licences, diagramme, protocole, commandes de déploiement, tests, métriques, limites, nettoyage et estimation de coût. Aucun résultat fictif.

## Labs issus de la veille du 21 novembre 2026

| Lab | Sujet | Issue | Matériel indicatif |
|---|---|---|---|
| AI-LAB-007 | Audit Open Weights / OSAID | [#11](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/11) | poste / VM sans GPU |
| AI-LAB-008 | Benchmark Inkling 2 Mini / Olala mini | [#12](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/12) | matériel compatible, mémoire importante pour Inkling |
| AI-LAB-009 | Valkey 9.1.4 vs 9.2.0 | [#13](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/13) | VM Ubuntu + Docker |
| AI-LAB-010 | RAG privé et données synthétiques | [#14](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/14) | VM Ubuntu, petit modèle |
| AI-LAB-011 | Sécurité Private AI | [#15](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/15) | VM Ubuntu + Docker |
| AI-LAB-012 | AI-as-a-Service : TCO et SLA | [#16](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/16) | VM + tableur |

**État :** issues de cadrage créées ; implémentations et résultats **non réalisés**. Les résultats doivent être mesurés et sourcés avant publication. Prévoir des tests avec données synthétiques.

## Compléments de la veille du 22 novembre 2026

| Source de veille | Action | Lab | Statut |
|---|---|---|---|
| [vLLM / Inkling 2](../watch/2026/11/AI-WATCH-20261122-01.md) | Tests GPU Ampere/Ada ajoutés à l'existant | [AI-LAB-008 #12](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/12) | À réaliser |
| [Rumble-2-Flash](../watch/2026/11/AI-WATCH-20261122-02.md) | **Nouveau :** benchmark ASR en français d'Afrique | [AI-LAB-013 #27](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/27) | À réaliser |
| [Hugging Face / OpenRouter](../watch/2026/11/AI-WATCH-20261122-03.md) | Scénarios de routage ajoutés à l'existant | [AI-LAB-012 #16](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/16) | À réaliser |

**Aucun résultat expérimental n'est encore affirmé.** Les nouveaux sujets enrichissent les labs déjà ouverts, sauf Speech AI qui constitue un banc d'essai distinct.


## Extensions WATCH — rattrapage du 30 décembre 2026

- [Matrice de couverture et backlog](watch-backfill-20261230.md) : 40 fiches, 37 rattachées à sept Labs existants, trois études sans nouveau Lab ; 39 JP nets indicatifs d'extensions techniques, hors études, attente et matériel.
- Statut : **PROPOSÉ / NOT_RUN**, sous réserve de validation éditoriale [PR #63](https://github.com/opensource-enterprise-factory/osef-ai-engineering/pull/63), audit des versions/licences et recette. Aucun jalon existant n'est remplacé.
