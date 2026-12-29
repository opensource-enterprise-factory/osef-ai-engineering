# COSS-20261229-02 — Docling.rs v2.127.1

**Statut :** brouillon revue | **Priorité :** P1 | publication 27/12/2026 ; vérification 29/12/2026.

## Faits et sources primaires
[Release](https://github.com/docling-project/docling.rs/releases/tag/v2.127.1), commit ebf4f98, correctif #1485 (2a9f0f0) : libération de l'arène ONNX Runtime lors de la réutilisation d'un convertisseur. [LICENSE MIT](https://github.com/docling-project/docling.rs/blob/master/LICENSE) ; [README](https://github.com/docling-project/docling.rs/blob/master/README.md) documente les ressources Adobe BSD-3-Clause dans les binaires. Modèles et composants tiers à inventorier au tag exact. Pas de gain de RAM mesuré par OSEF.

## Impact et opportunité OSEF
Banques, administrations, assurances : extraire textes et tableaux de dossiers francophones sur infrastructure locale. ADVISE : audit documentaire et règles de rétention ; BUILD : pipeline PDF/Office → Markdown/JSON → index privé ; OPERATE : qualité, supervision et mises à jour. Faisabilité haute en labo synthétique ; risques d'extraction erronée, fuite, consommation mémoire, parsing malveillant. Partenaire potentiel : communauté Docling. Offre [Enterprise Data Services](https://github.com/opensource-enterprise-factory/osef-tech-intelligence/issues/309).

## Lab / Meetup / contribution
Enrichir [AI-LAB-010](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/14) et [RAG privé](https://github.com/opensource-enterprise-factory/osef-ai-engineering/issues/20). Proposition 3 jours-ingénieur : corpus fictif PDF scannés et tableaux, exécuter versions 2.127.0/1 à configuration identique, mesurer RSS pic/fin, débit et fidélité, vérifier absence de sortie réseau, erreurs et reprise. Critère : rapport reproductible avec versions/digests, 100 documents minimum proposés, comparaison chiffrée et limites ; pas de seuil de gain présupposé. Meetup 60 min : démontrer extraction et limites. Contribution possible : fixture synthétique et test de régression, [guide amont](https://github.com/docling-project/docling.rs/blob/master/CONTRIBUTING.md). Action : préparer corpus et matrice des licences.

## Validation / limites
Revue documentaire au 29/12/2026 ; aucun essai, contrat, partenariat, prix, conformité ou résultat de production confirmé. Les actions, responsables-types et délais sont des propositions. Pas de nouveau SKU ; réutiliser les offres référencées après validation. Aucune prise de contact ni soumission upstream.
