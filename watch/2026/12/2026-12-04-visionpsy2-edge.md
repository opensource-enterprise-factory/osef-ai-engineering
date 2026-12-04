# VisionPsy2 — qualification Edge AI
Date de veille : 2026-12-04. Lancement rapporté : 2026-12-03 (heure inconnue). QVAC / Tether AI Research, équipe internationale.

## Sources primaires et limites
- https://huggingface.co/blog/qvac/visionpsy2-blog
- https://huggingface.co/qvac/VisionPsy2-490M/tree/5a6e1d4
- https://huggingface.co/qvac/VisionPsy2-850M/tree/b7281d8
- https://opensource.org/ai/open-source-ai-definition
Les deux model cards n'ont pas pu être rouvertes le 4 décembre lors de l'intégration. Les révisions abrégées et les valeurs ci-dessous proviennent de la fiche de veille initiale ; SHA complets, texte de licence et droits des datasets à revérifier avant exploitation.

## Ce qui change
Deux VLM annoncés de 490M et 850M paramètres ; tailles de dépôt rapportées 982 Mo et 1,72 Go, distinctes du pic RAM. Aucun benchmark OSEF réalisé.
## Classification et droits
Open Weights et Apache-2.0 déclarée dans la veille initiale, non reconfirmée à la révision exacte. Auditer filiation Qwen, ATTRIBUTIONS.md, FineVision et droits de chaque sous-ensemble, code d'entraînement et informations de données. OSAID 1.0 non établi.
## Intérêt pour l’Afrique francophone
Extraction documentaire locale et assistance visuelle à faible coût matériel : hypothèses à tester.
## Action OSEF
Extension Edge AI : matrice matériel, qualité, RAM, latence, énergie et coût par page validée.
## Lab à construire
Comparer OCR classique et deux VLM. Prérequis Linux, Python, moteur compatible, 50 images synthétiques annotées. Épingler les SHA après audit, mesurer exactitude par champ, abstention, p95, RSS et énergie si instrumentée, tester hors ligne. Succès : rapport reproductible et seuils métier prédéfinis ; aucune promesse de performance.
## Meetup afférent
IA visuelle locale : quel modèle pour quel matériel ? DSI, développeurs, industriels ; extension 25 min du #18, documents fictifs.
## Upstream / business
Cas reproductibles autorisés et non dupliqués ; Edge AI Engineering / IDP (Applications, Infra, Data). Aucun contrat, aucun tarif vérifié à nouveau.
## Déduplication et suivi
Recherches code et issues VisionPsy2 et date sans résultat ; chemin exact absent de main (404) ; recherche PR et branche par date sans résultat. Réutiliser #12, #18, #24 sous réserve de lecture. Rattachements proposés #1 #2 #3 #4 #6 #7 #8 #9. Pas de nouveau lab autonome créé. Déduplication non exhaustive des branches.