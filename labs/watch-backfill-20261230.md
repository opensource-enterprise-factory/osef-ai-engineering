# Rattrapage WATCH → Labs AI Engineering — 30 décembre 2026

**Statut : PROPOSÉ / NOT_RUN — aucune installation, recette, réservation de matériel ni attribution effectuée.** Ce dossier complète l'issue existante sans modifier ses tâches ni ses précédents jalons. Sources de veille : [PR #63](https://github.com/opensource-enterprise-factory/osef-ai-engineering/pull/63), instantané immuable [cb7b100fb912](https://github.com/opensource-enterprise-factory/osef-ai-engineering/commit/cb7b100fb9125812e7bbb5cb548c70776cc811a6). Les fiches sont des reconstitutions partielles ; les preuves et licences des versions exactes restent à valider. La validation éditoriale de #63 et le gate des droits #11 précèdent toute exécution. Pas de nouvelle issue, SKU, contact prospect ni contribution externe.

## Matrice de couverture
Les 40 fiches de #63 ont été relues. 37 fiches ont un rattachement principal unique aux sept Labs existants (responsable du protocole) ; les dépendances et renvois secondaires ne créent pas de nouveaux essais. Trois fiches restent au stade d'étude. Aucun Lab nouveau, aucune modification des 3 fiches WATCH et extensions du 27 décembre (#61), ni PR #62 COSS. L'issue reste le référentiel de suivi ; ces plans par PR sont à réconcilier avec les jalons existants avant exécution.

| Priorité proposée | Lab / issue | Fiches principales | JP nets indicatifs | Plan |
|---|---|---:|---:|---|
| P1 | AI-LAB-008 [#12](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/12) | 10 | 7 | [Extension](AI-LAB-008/watch-backfill-20261230.md) |
| P1 | AI-LAB-010 [#14](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/14) | 8 | 6.5 | [Extension](AI-LAB-010/watch-backfill-20261230.md) |
| P0 conditionnel | AI-LAB-011 [#15](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/15) | 7 | 6.5 | [Extension](AI-LAB-011/watch-backfill-20261230.md) |
| P1 | AI-LAB-015 [#40](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/40) | 1 | 2 | [Extension](AI-LAB-015/watch-backfill-20261230.md) |
| P2 | AI-LAB-017 [#42](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/42) | 3 | 5.5 | [Extension](AI-LAB-017/watch-backfill-20261230.md) |
| P1 | AI-LAB-018 [#46](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/46) | 6 | 6 | [Extension](AI-LAB-018/watch-backfill-20261230.md) |
| P1 | AI-LAB-020 [#48](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/48) | 2 | 5.5 | [Extension](AI-LAB-020/watch-backfill-20261230.md) |
| | Total | 37 | 39 | |

Charge indicative de conception et d'essais conditionnels, hors études ci-dessous, matériel/attente/avis juridique. Elle n'est ni un budget approuvé, ni un engagement de délai. Prioriser inventaire droits/versions #11 et sécurité #15/#46, puis RAG #14 et OCR #48, benchmarks #12 et serving #42, en tenant compte du gate MaaS #40. Mutualiser les fixtures et runner pour éviter le double comptage ; ajuster la charge en sprint planning. P0 seulement si présence exposée confirmée ; aucun incident client constaté. Les modèles massifs/infrastructure non disponibles restent en étude.

## Trois études sans nouveau Lab
| Fiche | Étude interne | Sortie / condition de reprise |
|---|---|---|
| [20261220-03](https://github.com/opensource-enterprise-factory/osef-ai-engineering/blob/cb7b100fb9125812e7bbb5cb548c70776cc811a6/watch/2026/12/AI-WATCH-20261220-03.md) | OpenAIFlex/SOGNO, Digital Twin énergie | Note faisabilité, simulation synthétique hors réseau réel, vérification des licences, choix d'un Lab existant seulement après mandat et sécurité OT/IT. 1 JP documentaire proposé (hors total). |
| [20261221-03](https://github.com/opensource-enterprise-factory/osef-ai-engineering/blob/cb7b100fb9125812e7bbb5cb548c70776cc811a6/watch/2026/12/AI-WATCH-20261221-03.md) | Africa AiPreneur Prize | Checklist éligibilité, critères MVP/traction, justificatifs et délais à vérifier ; aucun financement ni candidature. 0,5 JP documentaire proposé (hors total). |
| [20261229-03](https://github.com/opensource-enterprise-factory/osef-ai-engineering/blob/cb7b100fb9125812e7bbb5cb548c70776cc811a6/watch/2026/12/AI-WATCH-20261229-03.md) | DELTAS Africa | Mémo éligibilité, consortium, rôles/droits de données et capacité ; relire RFP complet avant décision ; aucun contact ni candidature. 1 JP documentaire proposé (hors total). |

## Séquence proposée et gate commun
1. Relecture humaine de [#63](https://github.com/opensource-enterprise-factory/osef-ai-engineering/pull/63) et de cette PR ; réconciliation avec les extensions et branches déjà ouvertes. Audit des SHA/licences au tag et provenance par #11. Les 15 dates non couvertes restent dans [le journal](https://github.com/opensource-enterprise-factory/osef-ai-engineering/blob/cb7b100fb9125812e7bbb5cb548c70776cc811a6/watch/2026/12/RATTRAPAGE-20261230.md) ; ne pas inventer de Lab pour ces jours.
2. Priorité sécurité #15/#46 : devise factice pour LiteLLM, données et secrets fictifs, aucune interaction externe ; preuve d'isolation avant démo. Puis corpus et ACL #14/#48, runner réutilisable #12, étude commerciale des droits #40 et serving #42 conditionné par capacité et support réels.
3. Manifestes, preuves, résultats bruts, tests, logs expurgés et revue indépendante ; NOT_RUN si contraintes. Pas de date de début ni de ressources affectées.
4. Restituer aux Meetups existants et offres #24/#26 (et #23/#31 lorsque pertinent) après recette et validation de droits. Aucun nouveau SKU, aucun prospect contacté, aucune soumission externe. Les Meetups et offres ne sont pas modifiés ici.

## Sources et limites
Sources primaires et limites sont consignées dans chacune des 40 fiches immuables et dans le journal. Aucune nouvelle vérification externe des sources ou des revisions exactes n'est revendiquée au-delà de la relecture des fiches de la PR #63 ; les versions non confirmées restent bloquantes. Les sources antérieures de l'issue demeurent intactes. Les tests/charges/seuils de cette extension sont des propositions à approuver avant mise en œuvre.
