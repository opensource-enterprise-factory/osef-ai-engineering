# OSEF AI — spécialisations commerciales issues de la veille du 28 novembre 2026

**Statut : brouillon interne de qualification, non contractuel.** Aucun client, partenariat, revenu ou benchmark confirmé. Trois spécialisations des familles existantes, pas trois familles supplémentaires. Tous les chiffres XOF/FCFA HT sont hypothèses internes, non prix de marché. Sources éditoriales : [PR #52](https://github.com/opensource-enterprise-factory/osef-ai-engineering/pull/52). Gates #33 ; acquisition #32.

## Hypothèses communes de coût
Coût direct ingénieur chargé indicatif : 80 000 FCFA/jour (8 h) ; autres coûts directs = environnement test, revue, outillage et provision d'aléas de mission. Coût total direct = jours × 80 000 + autres coûts ; marge contributive = prix − coût direct ; taux = marge/prix. Hors charges fixes, impôts, TVA, financement, commissions non prévues, matériel/production cloud, déplacements et licences commerciales externes à refacturer sur devis. Aucun salaire ni tarif fournisseur vérifié. Jours ingénieur distincts du délai calendaire. Support mensuel non cumulable, interventions hors quota sur devis. Prix des phases distincts ; pas de double facturation d'un même livrable. Le diagnostic MCP est un audit ciblé à périmètre réduit, distinct de la fourchette audit général 2–6 M du catalogue ; à valider #33.

## Enterprise Knowledge Graph AI
**Rattachement :** #31 / #23 ; labs #53 / #14 ; meetup #54.

**Clients et décideurs :** Banques, assurances, télécoms, administrations ; DSI/CDO, architecture d'entreprise, opérations.

**Proposition :** Réponses relationnelles traçables sur procédures, actifs et responsabilités ; complément du RAG privé, pas un chatbot générique.

**Architecture candidate :** PostgreSQL, Apache AGE, pgvector (ou Qdrant), Python, modèle/embeddings autorisés ; GraphRAG comme référence méthodologique.

| Prestation | Prix HT FCFA | Jours | Autres coûts FCFA | Coût direct FCFA | Marge FCFA | Taux | Périmètre et délai |
|---|---:|---:|---:|---:|---:|---:|---|
| Diagnostic | 1500000 | 6 | 150000 | 630000 | 870000 | 58.0% | 5–10 jours ouvrés ; cartographie, cas relationnels, droits, dossier go/no-go |
| POC comparatif | 5000000 | 24 | 580000 | 2500000 | 2500000 | 50.0% | 4–6 semaines ; corpus borné, baseline, graphe, ACL, rapport qualité/coût |
| Intégration | 12000000 | 60 | 1200000 | 6000000 | 6000000 | 50.0% | 8–12 semaines ; connecteurs bornés, IAM, recette, runbook, transfert |
| Support mensuel | 1000000 | 5 | 100000 | 500000 | 500000 | 50.0% | 5 jours ingénieur inclus ; suivi index, incidents, qualité et mises à jour |

**Recette :** 100 % scénarios ACL convenus, provenance des relations utilisées, amélioration qualité relationnelle à convenir (lab propose +10 points), aucune garantie d'exactitude parfaite.

**Compétences :** ADVISE : architecte Data/DSI ; BUILD : Data Engineer SQL/Cypher, AI Engineer, IAM ; OPERATE : SRE/DBA, sécurité et qualité.

**Partenaires potentiels (non contactés) :** Communautés Apache AGE et Microsoft GraphRAG (upstream), ESN Data régionales, hébergeurs privés ; à qualifier via compatibilité, droits, capacité, résidence et support.

**Acquisition :** Meetup GraphRAG #54, démonstration comparative validée, atelier CDO sur trois questions relationnelles, diagnostic puis POC. Qualifier sponsor, sources, droits, budget et métrique métier.

**Risques et exclusions :** Qualité des relations, coût d'extraction, fuite indirecte par graphe, obsolescence ; validation humaine, provenance et ACL avant traversée et génération. Aucune certification/homologation implicite. Production seulement après recette, revue juridique et validation de capacité.

## MCP Vulnerability Management
**Rattachement :** #26 ; labs #46 / #15 ; meetup #21.

**Clients et décideurs :** Banques, fintechs, télécoms, ESN ; RSSI, DSI, responsables DevSecOps et risques.

**Proposition :** Inventaire, qualification et maintien en sécurité des connecteurs MCP ; spécialisation AI Trust & Operations.

**Architecture candidate :** MCP, SBOM CycloneDX/SPDX selon outillage, OSV-Scanner, CI/CD, Docker sandbox, journaux ; Windows séparé si requis.

| Prestation | Prix HT FCFA | Jours | Autres coûts FCFA | Coût direct FCFA | Marge FCFA | Taux | Périmètre et délai |
|---|---:|---:|---:|---:|---:|---:|---|
| Audit initial | 1500000 | 6 | 120000 | 600000 | 900000 | 60.0% | 5–10 jours ouvrés ; jusqu'à 5 connecteurs, inventaire, avis, risques, plan |
| Remédiation pilote | 3000000 | 14 | 280000 | 1400000 | 1600000 | 53.3% | 2–4 semaines ; jusqu'à 5 connecteurs, patchs, contrôles défensifs et rollback sûr |
| Industrialisation | 6000000 | 28 | 560000 | 2800000 | 3200000 | 53.3% | 4–6 semaines ; CI, politique versions, runbooks et transfert sur périmètre borné |
| Surveillance mensuelle | 750000 | 3 | 60000 | 300000 | 450000 | 60.0% | 3 jours ingénieur inclus ; veille, triage, rapport et suivi patchs |

**Recette :** Inventaire et couverture définis, 100 % scénarios autorisés/refusés convenus, traçabilité des correctifs et exceptions ; aucune certification ni promesse de correction tierce.

**Compétences :** ADVISE : RSSI/consultant ; BUILD : DevSecOps Python/Node, IAM ; OPERATE : analyste vulnérabilités/SRE.

**Partenaires potentiels (non contactés) :** Communautés MCP et OpenSSF/OSV, MSSP et ESN régionales ; évaluer autorisations, escalade, compétences et confidentialité.

**Acquisition :** Meetup MCP #21, checklist d'inventaire, entretien RSSI sur versions/exposition, audit payé, remédiation puis surveillance. Aucune sollicitation automatique.

**Risques et exclusions :** Avis incomplets, faux positifs, rupture de compatibilité, exposition des secrets ; autorisation écrite, sandbox, tests non destructifs, pas de garantie zéro vulnérabilité. Aucune certification/homologation implicite. Production seulement après recette, revue juridique et validation de capacité.

## Edge AI Engineering
**Rattachement :** #24 ; labs #12 / #48 ; meetup #18.

**Clients et décideurs :** PME, cabinets professionnels, organisations multisites ; DG, DSI, responsables IT, ESN et fournisseurs cloud.

**Proposition :** Qualifier et intégrer des modèles locaux adaptés aux ressources réellement disponibles ; spécialisation Private AI Platform.

**Architecture candidate :** WePocketModel et GGUF comme candidats, moteur compatible vérifié par mode, Python, Linux, télémétrie ; MLX optionnel sur Apple Silicon.

| Prestation | Prix HT FCFA | Jours | Autres coûts FCFA | Coût direct FCFA | Marge FCFA | Taux | Périmètre et délai |
|---|---:|---:|---:|---:|---:|---:|---|
| Diagnostic matériel | 1000000 | 4 | 120000 | 440000 | 560000 | 56.0% | 3–5 jours ouvrés ; inventaire, licence, cas d'usage et go/no-go |
| POC local | 2500000 | 12 | 240000 | 1200000 | 1300000 | 52.0% | 2–3 semaines ; une machine, trois tâches si compatibles, corpus fictif, benchmark |
| Installation / intégration | 5000000 | 24 | 480000 | 2400000 | 2600000 | 52.0% | 3–6 semaines ; une instance, interface bornée, sécurité, tests, formation |
| Support mensuel | 500000 | 2 | 60000 | 220000 | 280000 | 56.0% | 2 jours ingénieur inclus ; maintenance, suivi qualité et incident |

**Recette :** Compatibilité et licence par mode, seuils de qualité convenus, absence d'OOM dans charge définie, mesures reproductibles, aucun automatisme décisionnel sensible.

**Compétences :** ADVISE : architecte AI/infra ; BUILD : ingénieur Linux/CPU/GPU, Python, évaluation multimodale ; OPERATE : support et SRE.

**Partenaires potentiels (non contactés) :** Communautés Tencent WePocketModel et moteur compatible, intégrateurs matériels, fournisseurs cloud africains et ESN PME ; aucune relation commerciale confirmée.

**Acquisition :** Meetup Edge #18, démonstration sur matériel inventorié, entretien DG/IT sur coût et confidentialité, diagnostic puis POC payé ; canal ESN et revendeurs à qualifier.

**Risques et exclusions :** OOM, modes non supportés, qualité FR insuffisante, licence tierce ; inventaire, tests réels, seuils convenus, fallback ou no-go. Aucune certification/homologation implicite. Production seulement après recette, revue juridique et validation de capacité.

## SLA candidats — à contractualiser, aucun engagement actuel
| Niveau | Fenêtre proposée (UTC) | P1 accusé de réception | P2 | P3 | Limites |
|---|---|---|---|---|---|
| Standard inclus dans support ci-dessus | lun–ven 08h–17h hors jours fériés contractuels | 4 h ouvrées | 8 h ouvrées | 2 jours ouvrés | délai de prise en charge, non de résolution ; quota de jours |
| Étendu sur devis | couverture à définir après staffing | 1 h cible | 4 h cible | 1 jour ouvré cible | aucune astreinte 24/7 avant capacité, coût et contrat validés |
P1 = service critique indisponible ou incident de sécurité confirmé sur périmètre ; P2 = dégradation importante ; P3 = demande normale. Horloge démarre à réception via canal convenu ; pause documentée si dépendance client/tiers, pas pour indisponibilité OSEF. P1 sécurité : triage et plan de confinement avec autorisation ; pas de délai garanti de publication de patch fournisseur. GraphRAG : suivi index et fraîcheur à convenir ; Edge : assistance sur matériel qualifié ; disponibilité plateforme non garantie par support seul. Si hébergement managé, objectif candidat 99,5% mensuel uniquement après tests et RACI, disponibilité = minutes service disponible / minutes contractuelles, exclusions et crédits à négocier ; pas de SLA 99,99% implicite. RTO/RPO selon tests et architecture, hors engagement avant validation.
## RACI et conditions
Client : sponsor, droits données, acceptation, accès et infrastructure convenue ; OSEF ADVISE : scope/licences/risques ; BUILD : intégration et recette PR-only ; OPERATE : support borné, remontées incidents ; fournisseur : capacité et SLA contractuel propre. Aucune donnée réelle dans GitHub public. DPA/confidentialité, localisation, droit applicable et réglementation sectorielle à examiner par pays avant signature. Facturation proposée diagnostic 50% commande/50% livraison ; POC et intégration 40/40/20 aux jalons acceptés ; support mensuel d'avance, à négocier. Dépenses tierces préapprouvées ; changements de périmètre par avenant.
## Acquisition 90 jours (objectifs, non prévisions)
J1–30 : valider labs et fiches, nommer owners, 5 entretiens par spécialisation (15 au total), préparer supports #54/#21/#18. J31–60 : meetups si labs validés, 6 besoins qualifiés au total et 3 propositions diagnostic. J61–90 : objectif 2 diagnostics signés au total et 1 proposition POC si besoin confirmé. CRM privé, consentement, aucun prospect nominatif public ; suivre entretiens réels, conversion, CA signé/facturé/encaissé, marge réelle, charge support et satisfaction. Revue hebdo #32, gate financier/juridique #33. Partenaires : diligence technique, références, licences, capacité, sécurité, tarifs et RACI ; aucun accord annoncé.
## Sensibilité
Si coût jour passe de 80 000 à 100 000, GraphRAG POC : coût 2 980 000, marge 2 020 000 (40,4%); MCP audit : coût 720 000, marge 780 000 (52%); Edge POC : coût 1 440 000, marge 1 060 000 (42,4%). Rechiffrer toute mission si marge contributive cible interne proposée de 40% non atteinte ; ce seuil n'est pas bénéfice net.
## Sources techniques (pas sources de prix)
https://github.com/opensource-enterprise-factory/osef-ai-engineering/pull/52 ; https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/53 ; https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/46 ; https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/12
https://github.com/apache/age ; https://github.com/pgvector/pgvector ; https://github.com/microsoft/graphrag
https://github.com/modelcontextprotocol/servers ; https://github.com/ossf/osv-schema
https://github.com/Tencent/WePocketModel ; https://opensource.org/ai/open-source-ai-definition
