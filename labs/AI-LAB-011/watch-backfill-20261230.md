# AI-LAB-011 — Sécurité Private AI : isolation, secrets et prompt injection — extension WATCH du 30 décembre 2026

Issue canonique : [#15](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/15). Priorité proposée : **P0 conditionnel (si composant exposé en parc, non confirmé) / P1 cadrage**. Charge : **6.5 jours-personne (JP)** indicatifs nets ; hors attente GPU, avis juridique, fournisseurs et budget. Profils proposés, aucun membre affecté.

**Statut : PROPOSÉ / NOT_RUN — aucune installation, recette, réservation de matériel ni attribution effectuée.** Ce dossier complète l'issue existante sans modifier ses tâches ni ses précédents jalons. Sources de veille : [PR #63](https://github.com/opensource-enterprise-factory/osef-ai-engineering/pull/63), instantané immuable [cb7b100fb912](https://github.com/opensource-enterprise-factory/osef-ai-engineering/commit/cb7b100fb9125812e7bbb5cb548c70776cc811a6). Les fiches sont des reconstitutions partielles ; les preuves et licences des versions exactes restent à valider. La validation éditoriale de #63 et le gate des droits #11 précèdent toute exécution. Pas de nouvelle issue, SKU, contact prospect ni contribution externe.

## Objectif
Consolider contrôle d'accès, sécurité d'artefacts, isolation du serving, gouvernance workflows et intégrité de facturation avec une seule recette transverse ; #46 porte la recette spécifique MCP.

## Architecture proposée
Clients fictifs A/B → API privée/identités et règles deny-by-default → services isolés par tenant et exécution sans privilège → stockage d'artefacts inertes vérifiés → logs expurgés, registre de dépenses simulé et alertes → recette CI, patch/rollback sûr. Réutiliser politiques #39 et fixtures #46, sans reprendre leurs tests.

## Prérequis et gate
Maquette jetable Linux, 4 vCPU/8 Gio indicatifs, conteneurs non privilégiés, egress fermé, comptes et secrets factices ; inventaire SBOM, tags/commits, avis et release corrigée confirmés avant exécution. Aucun réseau tiers, aucun exploit.

## Rattachements et scénarios d'essai
Chaque ligne est un scénario de conception, non exécuté ; vérifier source primaire, date d'annonce distincte de la veille, artefact, révision immuable, licence et droits de données avant GO. Les liens pointent vers les fiches relues de #63, qui contiennent les sources primaires et réserves originales ; aucune affirmation de licence ou de disponibilité nouvelle.

| Fiche WATCH | Sujet | Protocole spécifique |
|---|---|---|
| [20261216-03](https://github.com/opensource-enterprise-factory/osef-ai-engineering/blob/cb7b100fb9125812e7bbb5cb548c70776cc811a6/watch/2026/12/AI-WATCH-20261216-03.md) | Network AI | Contrôles d'accès aux demandes d'approbation par rôle/tenant, tests d'autorisation bénins et journal de révocation ; correctif à confirmer. |
| [20261219-02](https://github.com/opensource-enterprise-factory/osef-ai-engineering/blob/cb7b100fb9125812e7bbb5cb548c70776cc811a6/watch/2026/12/AI-WATCH-20261219-02.md) | lm-evaluation-harness | Gate d'admission de données et évaluateurs approuvés, input inerte et exécution confinée, tests de rejet de formats non autorisés, correctif à confirmer. |
| [20261220-01](https://github.com/opensource-enterprise-factory/osef-ai-engineering/blob/cb7b100fb9125812e7bbb5cb548c70776cc811a6/watch/2026/12/AI-WATCH-20261220-01.md) | LiteLLM | Facturation simulée, requêtes légitimes/refusées et retries, réconciliation registre, zéro montant indu pour refus d'authentification selon périmètre. |
| [20261221-01](https://github.com/opensource-enterprise-factory/osef-ai-engineering/blob/cb7b100fb9125812e7bbb5cb548c70776cc811a6/watch/2026/12/AI-WATCH-20261221-01.md) | SGLang / vLLM | Séparer avis SGLang et vLLM, permissions réseau/poids et logs ; tests sur version corrigée validée ; ne pas attribuer les CVE SGLang à vLLM. |
| [20261226-03](https://github.com/opensource-enterprise-factory/osef-ai-engineering/blob/cb7b100fb9125812e7bbb5cb548c70776cc811a6/watch/2026/12/AI-WATCH-20261226-03.md) | n8n / Pi Roam | RBAC workflow, exécution à droits minimaux et isolation ; Pi Roam seulement contexte alpha, pas de déploiement sans audit. #46 réutilise politique et contrôles. |
| [20261228-02](https://github.com/opensource-enterprise-factory/osef-ai-engineering/blob/cb7b100fb9125812e7bbb5cb548c70776cc811a6/watch/2026/12/AI-WATCH-20261228-02.md) | Oumi | Admission d'artefacts, digest, formats approuvés et fichiers factices inertes ; aucun objet malveillant ; commit correctif et release à confirmer. |
| [20261229-02](https://github.com/opensource-enterprise-factory/osef-ai-engineering/blob/cb7b100fb9125812e7bbb5cb548c70776cc811a6/watch/2026/12/AI-WATCH-20261229-02.md) | MaxKB | Tests de rôles et séparation des configurations/secrets factices, révocation, journal et version corrigée confirmée ; liaison #46, pas de duplication. |

## Backlog technique et charge
Exécution séquentielle après gate sources/licences, validation des seuils et accord sur ressources ; les tâches sont additionnelles, à réconcilier avec l'issue avant allocation.

| Tâche | Travail / dépendance | JP | Profil |
|---|---|---:|---|
| S1 | Inventorier composants, advisories, statut versions/correctifs/droits ; trier pertinence parc | 1.5 | Security/SRE |
| S2 | Après S1 : Construire matrice rôles, fixtures inertes, configuration et SBOM réutilisables | 1.5 | DevSecOps |
| S3 | Après S2 : Recette défensive des 7 scénarios, budget et approbation, traces expurgées ; pas de code d'exploitation | 2.5 | QA/Security |
| S4 | Après S3 : Simulation patch/rollback vers version sûre, revue CI/risques résiduels et rapport | 1 | SRE + relecteur |
| | Total net proposé | 6.5 | |

## Critères de validation à approuver
- [ ] 100 % des contrôles autorisé/refusé convenus passent, zéro fuite marqueur fictif et zéro débit indu dans scénario du registre ; inventaire version/digest et état correctif par composant, rollback documenté et testé si environnement disponible ; tout écart sécurité bloque GO. Pas de test externe.
- [ ] Manifeste, sources/version/licence, nomenclature, paramètres et jeu de test versionnés ; scripts et commandes reproductibles, résultats négatifs et limites conservés.
- [ ] Rapport GO/NO-GO relu indépendamment ; aucune revendication production avant recette et validation.

## Livrables et rattachements
Dans le dossier du Lab existant : manifeste, protocole, fixtures synthétiques, tests, mesures brutes si exécutées, runbook/rollback et rapport de décision ; ajouter par PR seulement après vérification des fichiers en place. Ne pas créer de stack concurrente.
- Dépendances / réutilisations : [#11](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/11), [#39](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/39), [#46](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/46), [#42](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/42), [#16](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/16).
- Meetups existants candidats : [#21](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/21) ; démonstration seulement après recette, aucun programme modifié.
- Offres existantes candidates : [#26](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/26), [#24](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/24) ; ADVISE audit/faisabilité, BUILD maquette autorisée, OPERATE mesures et contrôles récurrents ; aucune tarification ni engagement.
- Upstream : Proposer après revue tests de non-régression défensifs et documentation de configuration, vérifier tickets et divulgation responsable ; aucun signalement envoyé.
