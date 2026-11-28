# Business plan OSEF AI Engineering 2027

Brouillon stratégique, 29 novembre 2026. Tous les chiffres en millions FCFA XOF HT, hypothèses et non prévisions de ventes. Aucun contrat ni financement acquis. Périmètre : catalogue existant et spécialisations ; pas de double comptage de familles. Sources internes : [catalogue](../COMMERCIAL-CATALOGUE.md), [fiches](../OFFER-CARDS.md), [PR #55](https://github.com/opensource-enterprise-factory/osef-ai-engineering/pull/55), [acquisition #32](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/32), [validation #33](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/33). Les autres veilles non intégrées en offres dans le dépôt restent options non budgétées sauf SKU explicitement décrit.

## Stratégie et catalogue
Positionnement : intégrer et exploiter des composants ouverts chez les entreprises d'Afrique francophone, sans acheter de GPU avant contrats. ADVISE (diagnostics), BUILD (POC/intégration), OPERATE (support). Priorités : Knowledge/RAG, MCP Security et Edge ; GraphRAG après baseline. Cibles : DSI/CDO banques, assurances, télécoms, administrations ; DG PME ; ESN/cloud via #25. Familles et rattachements : AI Data Foundation (#23) / Enterprise Knowledge (#31) : RAG, GraphRAG, Speech, Translation, IDP, corpus linguistiques ; Private AI (#24) : Edge, réversibilité et serving ; Trust (#26) : MCP, FinOps/observabilité, supply chain et agents ; Infrastructure Engineering (#2/#6) : sizing, optimisation et mutualisation ; Industry AI Solutions (#8) : décision/workflow, catalogues et applications spécialisées ; AI Training & Advisory (#8) : formation, qualification de licences ; Partner Lab (#25) canal transversal, facturé seulement sur mission indépendante. Les spécialisations sans SKU dédié sont couvertes par le SKU générique de leur famille, sans revenu additionnel automatique. Aucun revenu de marketplace, subvention ou revente de matériel supposé.

## Prix et charges unitaires
Les 12 SKU GraphRAG/MCP/Edge reprennent PR #55 ; autres valeurs nouvelles hypothèses à approuver #33. Un contrat n'est imputé qu'à un SKU par livrable ; pas de double facturation ; support seulement après recette ou audit autorisant surveillance.

| SKU | Service | Prix | Jours | Autres directs | Durée mois |
|---|---|---:|---:|---:|---:|
| KD | Knowledge/Data diagnostic | 1 | 4 | 0.12 | 1 |
| KP | Knowledge RAG POC | 4 | 18 | 0.56 | 2 |
| KI | Knowledge intégration | 8 | 40 | 0.8 | 3 |
| KS | Knowledge support | 0.75 | 3 | 0.06 | 1 |
| GD | GraphRAG diagnostic | 1.5 | 6 | 0.15 | 1 |
| GP | GraphRAG POC | 5 | 24 | 0.58 | 2 |
| GI | GraphRAG intégration | 12 | 60 | 1.2 | 3 |
| GS | GraphRAG support | 1 | 5 | 0.1 | 1 |
| PD | Private AI diagnostic | 1.5 | 6 | 0.12 | 1 |
| PP | Private AI POC | 5 | 24 | 0.58 | 2 |
| PI | Private AI déploiement | 12 | 60 | 1.2 | 3 |
| PS | Private AI support | 1.5 | 7 | 0.14 | 1 |
| ED | Edge diagnostic | 1 | 4 | 0.12 | 1 |
| EP | Edge POC | 2.5 | 12 | 0.24 | 1 |
| EI | Edge intégration | 5 | 24 | 0.48 | 2 |
| ES | Edge support | 0.5 | 2 | 0.06 | 1 |
| TA | Trust audit général | 2.5 | 12 | 0.24 | 1 |
| TR | Trust remédiation | 4 | 20 | 0.4 | 2 |
| TS | Trust support | 1 | 5 | 0.1 | 1 |
| MA | MCP audit | 1.5 | 6 | 0.12 | 1 |
| MP | MCP remédiation | 3 | 14 | 0.28 | 2 |
| MI | MCP industrialisation | 6 | 28 | 0.56 | 2 |
| MS | MCP surveillance | 0.75 | 3 | 0.06 | 1 |
| ID | Infrastructure sizing | 2 | 9 | 0.28 | 1 |
| IP | Infrastructure optimisation | 5 | 24 | 0.58 | 2 |
| CP | Partner Lab cloud (mission facturée) | 3 | 14 | 0.28 | 2 |
| SP | Speech AI POC | 3 | 14 | 0.38 | 2 |
| TP | Translation AI POC | 3 | 14 | 0.38 | 2 |
| DP | Intelligent Document Processing POC | 4 | 18 | 0.56 | 2 |
| LP | African Language Data Foundation pilote | 3 | 14 | 0.38 | 2 |
| WP | AI Decision / Workflow POC | 4 | 18 | 0.56 | 2 |
| AC | Formation intra / advisory | 1.5 | 5 | 0.2 | 1 |

Coût jour 0,08 M (80 000 FCFA), autres directs lab/outils/revue ; prestations multi-mois coûts/jours répartis uniformément, CA reconnu à recette finale. Encaissement simplifié 70% mois de recette, 30% mois suivant ; aucun acompte supposé, support inclus dans même convention conservatrice. Pas de créance initiale. Coûts payés mois encouru. Pas de TVA, impôts, dette, amortissements ni rémunération du fondateur hors charges listées ; résultat opérationnel de gestion avant impôts et amortissements, pas bénéfice net. Investissement initial cash distinct. Matériel de production client, cloud et licences tierces refacturés hors modèle. Pas de double comptage rémunération des ingénieurs variables et coordination fixe.

## Charges fixes mensuelles et capacité
Hypothèse vivier partagé de 20 ingénieurs à confirmer ; 6/10/16 affectés selon scénario, 8 jours disponibles par mois par ingénieur, 75% facturables ; 25% pour labs, upstream, avant-vente et coordination (non facturé, supposé non rémunéré séparément au-delà du forfait fixe ; à valider). Surplus acheté au coût marginal 120 k/jour (80 k déjà inclus +40 k prime), conditionné à disponibilité et validation sécurité. Pas de 24/7 ; contrat seulement si planning nominatif et couverture métier validés. Affectations à temps partiel, pas recrutement salarié présumé.

| Scénario | Coordination | Commercial | Labs/cloud | Admin/juridique | Meetups/marketing | Réserve fixe | Total/mois | Investissement initial | Trésorerie initiale hypothétique |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Prudent | 0.35 | 0.2 | 0.15 | 0.12 | 0.18 | 0.1 | 1.100 | 1.5 | 8 |
| Central | 0.65 | 0.35 | 0.25 | 0.18 | 0.3 | 0.17 | 1.900 | 2.5 | 12 |
| Ambitieux | 1 | 0.55 | 0.4 | 0.25 | 0.5 | 0.3 | 3.000 | 4 | 18 |

## Trois scénarios et seuil de rentabilité
Seuil annuel de CA = charges fixes / taux de marge contributive du mix (inclut prime sous-traitance) ; approximation à mix constant, ne garantit pas la trésorerie. Trésorerie initiale nécessaire au minimum = apport initial - minimum de trésorerie (plancher zéro), si positif ; prévoir réserve supplémentaire de 2 mois de charges fixes et risque retard. MRR = revenu support de décembre, pas ARR contracté.

| Scénario | CA | Directs | Fixes | Résultat op. | Seuil CA | Jours utilisés / capacité | Surplus mensuel cumulé | MRR déc. | Encaissements | Créances fin | Cash min | Cash fin |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Prudent | 26.500 | 12.080 | 13.200 | 1.220 | 24.258 | 114.000 / 432 | 0.000 | 0.750 | 25.075 | 1.425 | 2.360 | 6.295 |
| Central | 84.000 | 39.330 | 22.800 | 21.870 | 42.874 | 382.000 / 720 | 0.000 | 3.000 | 81.600 | 2.400 | 4.120 | 28.970 |
| Ambitieux | 139.500 | 66.310 | 36.000 | 37.190 | 68.616 | 644.000 / 1152 | 0.000 | 6.250 | 137.325 | 2.175 | 6.932 | 49.015 |

## Objectifs mensuels — scénario central
| Mois | Entretiens cibles | Propositions cibles | Démarrages SKU hors support | CA livré | Jours | Cash fin | MRR |
|---|---:|---:|---|---:|---:|---:|---:|
| 1 | 5 | 1 | MA | 1.500 | 6.000 | 8.050 | 0.000 |
| 2 | 5 | 1 | KD, ED | 2.000 | 8.000 | 7.120 | 0.000 |
| 3 | 5 | 1 | MP, KP | 0.000 | 16.000 | 4.120 | 0.000 |
| 4 | 6 | 2 | EP, AC | 11.000 | 33.000 | 6.420 | 0.000 |
| 5 | 6 | 2 | GD, MI | 2.250 | 23.000 | 7.065 | 0.750 |
| 6 | 6 | 2 | GP, KI | 6.750 | 42.333 | 6.282 | 0.750 |
| 7 | 6 | 2 | EI, TA | 8.250 | 52.333 | 6.898 | 0.750 |
| 8 | 6 | 2 | ID, PD | 17.250 | 43.333 | 15.115 | 0.750 |
| 9 | 6 | 2 | GI, CP | 2.000 | 35.000 | 16.270 | 2.000 |
| 10 | 6 | 2 | SP, AC | 6.500 | 47.000 | 14.650 | 2.000 |
| 11 | 6 | 2 | DP, MA | 18.500 | 50.000 | 22.480 | 2.000 |
| 12 | 6 | 2 | ED | 8.000 | 26.000 | 28.970 | 3.000 |

Objectifs commerciaux non prévisions : Q1 valider deux labs et offres, 15 entretiens ; Q2 meetups si preuves, 2 POC reproductibles ; Q3 industrialisation et partenariats conditionnels ; Q4 renouvellements et arbitrage 2028. CRM privé, aucune identité publiée. Qualification budget/sponsor/données/critères, acompte à négocier, pas de démarrage sans bon de commande et capacité. Chaque ligne est une mission, non un client unique ; les démarrages supposent pipeline suffisamment mature, notamment janvier. Les supports sont des cohortes hypothétiques, démarrent après prestations correspondantes ; vérifier contrat individuel.

## Risques, gouvernance et décision
Revue hebdo ventes (#32), mensuelle trésorerie/capacité (#33), trimestrielle portefeuille. Gate : modèle/licence exacts, sécurité, tests, contrat, DPA et fiscalité locale, marge cible >=40%, calendrier et SLA réels. Si cash projeté sous 2 mois de fixes, différer dépenses, négocier acomptes ou réduire charge ; si capacité dépassée, sous-traiter seulement si qualifiée ou reporter ventes. Sensibilités à exécuter : délai encaissement 60/90j, coût jour +25%, conversion -30%, coût cloud réel, réserve impayés ; pas de dette présumée. Distinguer CA signé/facturé/encaissé. SLA standard ouvré seulement, aucun 24/7 sans staffing et devis. Partenariats cloud sans engagement confirmé.

## Reproduction
`python3 model.py` depuis ce dossier génère trois CSV à partir de assumptions.json. Les CSV livrés contiennent chaque mois, CA, coûts, jours, capacité, surplus, MRR, cash, investissements et résultat. Les chiffres arrondis sont de présentation. Modèle non audité ; actualiser avec coûts, capacité et pipeline réels avant décisions.

## Stress tests du scénario central
Hypothèses alternatives calculées, volumes fractionnaires uniquement dans la sensibilité proportionnelle (pas un planning contractuel). Réserve cible = 3,8 M (deux mois de fixes). Apport supplémentaire = max(0, réserve - cash minimum).

| Cas | CA | Résultat op. | Cash min | Cash fin | Apport supplémentaire pour réserve |
|---|---:|---:|---:|---:|---:|
| Base | 84.000 | 21.870 | 4.120 | 28.970 | 0.000 |
| Encaissement intégral M+2 | 84.000 | 21.870 | -5.627 | 4.870 | 9.427 |
| Encaissement intégral M+3 | 84.000 | 21.870 | -11.960 | -1.630 | 15.760 |
| Coût jour +25% | 84.000 | 14.230 | 3.285 | 21.330 | 0.515 |
| Volume -30% (approximation proportionnelle) | 58.800 | 8.469 | 3.689 | 16.289 | 0.111 |
| M+2 et coût jour +25% | 84.000 | 14.230 | -9.690 | -2.770 | 13.490 |

Contrôle : les CSV ont été calculés par une implémentation JavaScript de la logique publiée ; le script Python fourni n'a pas été exécuté dans cet environnement. Reproduction Python et validation finance requises.
