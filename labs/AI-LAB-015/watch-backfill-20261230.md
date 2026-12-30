# AI-LAB-015 — Tencent Hy4 : audit licence MaaS et faisabilité GPU — extension WATCH du 30 décembre 2026

Issue canonique : [#40](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/40). Priorité proposée : **P1**. Charge : **2 jours-personne (JP)** indicatifs nets ; hors attente GPU, avis juridique, fournisseurs et budget. Profils proposés, aucun membre affecté.

**Statut : PROPOSÉ / NOT_RUN — aucune installation, recette, réservation de matériel ni attribution effectuée.** Ce dossier complète l'issue existante sans modifier ses tâches ni ses précédents jalons. Sources de veille : [PR #63](https://github.com/opensource-enterprise-factory/osef-ai-engineering/pull/63), instantané immuable [cb7b100fb912](https://github.com/opensource-enterprise-factory/osef-ai-engineering/commit/cb7b100fb9125812e7bbb5cb548c70776cc811a6). Les fiches sont des reconstitutions partielles ; les preuves et licences des versions exactes restent à valider. La validation éditoriale de #63 et le gate des droits #11 précèdent toute exécution. Pas de nouvelle issue, SKU, contact prospect ni contribution externe.

## Objectif
Actualiser l'audit MaaS Hy4 du Lab existant en distinguant GLM-5.4, Hy4.1-flash et anciennes variantes. Fournir une décision droits/capacité ; le benchmark appartient à #12.

## Architecture proposée
Sources officielles → registre artefacts/licences et historiques immuables → grille droits (auto-hébergement interne, redistribution, dérivés, MaaS, API) → note risques et exigences capacité → revue juridique/technique → transfert uniquement des candidats GO au runner #12.

## Prérequis et gate
Poste Git/navigateur, accès aux cartes et textes officiels, aucun GPU requis pour audit. Vérifier poids/code/données/dépendances et modalités pays/contrats ; licence personnalisée n'est pas Apache standard, pas d'OSAID déduit.

## Rattachements et scénarios d'essai
Chaque ligne est un scénario de conception, non exécuté ; vérifier source primaire, date d'annonce distincte de la veille, artefact, révision immuable, licence et droits de données avant GO. Les liens pointent vers les fiches relues de #63, qui contiennent les sources primaires et réserves originales ; aucune affirmation de licence ou de disponibilité nouvelle.

| Fiche WATCH | Sujet | Protocole spécifique |
|---|---|---|
| [20261226-01](https://github.com/opensource-enterprise-factory/osef-ai-engineering/blob/cb7b100fb9125812e7bbb5cb548c70776cc811a6/watch/2026/12/AI-WATCH-20261226-01.md) | GLM-5.4 / Hy4.1-flash | Vérifier date des poids et révision exacte, séparer disponibilité API/poids et licences, conditions MaaS/redistribution, coût théorique pour poids totaux ; test qualité/p95/VRAM uniquement via #12 après GO. |

## Backlog technique et charge
Exécution séquentielle après gate sources/licences, validation des seuils et accord sur ressources ; les tâches sont additionnelles, à réconcilier avec l'issue avant allocation.

| Tâche | Travail / dépendance | JP | Profil |
|---|---|---:|---|
| L1 | Épingler cartes, licence exacte, SHA et provenance pour les deux variantes | 0.5 | ML/veille |
| L2 | Après L1 : Matrice droits/dépendances, conditions commerciales et questions conseil juridique | 1 | Conformité/licences |
| L3 | Après L2 : Capacité hypothétique, décision GO/NO-GO et relecture indépendante ; transfert #12 | 0.5 | Architecte/ML |
| | Total net proposé | 2 | |

## Critères de validation à approuver
- [ ] 100 % artefacts et scénarios de droits classés (autorisé/interdit/indéterminé), SHA et licence exacts ou motif bloquant ; avis juridique avant MaaS ; aucun téléchargement, benchmark ou vente si non autorisé.
- [ ] Manifeste, sources/version/licence, nomenclature, paramètres et jeu de test versionnés ; scripts et commandes reproductibles, résultats négatifs et limites conservés.
- [ ] Rapport GO/NO-GO relu indépendamment ; aucune revendication production avant recette et validation.

## Livrables et rattachements
Dans le dossier du Lab existant : manifeste, protocole, fixtures synthétiques, tests, mesures brutes si exécutées, runbook/rollback et rapport de décision ; ajouter par PR seulement après vérification des fichiers en place. Ne pas créer de stack concurrente.
- Dépendances / réutilisations : [#11](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/11), [#12](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/12), [#16](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/16).
- Meetups existants candidats : [#17](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/17), [#18](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/18) ; démonstration seulement après recette, aucun programme modifié.
- Offres existantes candidates : [#24](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/24) ; ADVISE audit/faisabilité, BUILD maquette autorisée, OPERATE mesures et contrôles récurrents ; aucune tarification ni engagement.
- Upstream : Questions de clarification documentaire aux mainteneurs préparées seulement après vérification, pas de contact.
