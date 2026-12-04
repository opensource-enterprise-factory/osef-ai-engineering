# Agents vocaux — SOV-Omni-1-Mini et EVA-Multilingual
Veille : 2026-12-04. ServiceNow : publication 2026-12-02 (fenêtre élargie), Salesforce : lancement rapporté 2026-12-03. Amérique du Nord, application Afrique francophone.
## Sources primaires
- https://huggingface.co/blog/ServiceNow-AI/eva-bench-goes-multilingual (reconsultée le 4 décembre)
- https://github.com/ServiceNow/eva
- https://huggingface.co/blog/salesforce-sovereign-intelligence/sov-omni-1-mini
- https://huggingface.co/salesforce-sovereign-intelligence/SOV-Omni-1-Mini/tree/7afe525
- https://www.gnani.ai/press-releases/gnani-ai-launches-evon-3-5-indic-language-model
- https://ucrel.github.io/AI4Impact2026/
## Ce qui change
ServiceNow confirme 213 scénarios, neuf langues, six systèmes ; baisse moyenne EVA-A pass@1 de 17 points et EVA-X de 11 points hors anglais. Français européen, pas de validation africaine, interlocuteurs simulés. Salesforce : la fiche initiale rapporte 31B, 62,8 Go, audio vers texte/appels d'outils, anglais, TTS externe ; model card inaccessible lors de la revérification, données non reconfirmées. Gnani et atelier igbo-anglais : pistes de veille initiale non revérifiées ici, pas de résultats revendiqués.
## Classification et droits
SOV : Open Weights / Apache-2.0 déclarée initialement, révision abrégée 7afe525 non reconfirmée ; SHA complet, Gemma, encodeur et datasets à auditer. EVA est un outil d'évaluation, licence du commit et droits des voix/données non vérifiés. OSAID 1.0 non établi. Gnani : API, accès aux poids non confirmé.
## Intérêt pour l’Afrique francophone
Mesurer réalisation des tâches, accents, alternance linguistique et identifiants dictés ; ne pas extrapoler les résultats anglais.
## Action OSEF
Extension Speech AI #27 et Data Foundation #23 ; fiche de localisation des scénarios.
## Lab à construire
Prérequis corpus consenti ou synthétique, locuteurs, Python, ASR/TTS, CRM fictif, EVA après audit. Construire 30 scénarios, annoter les résultats, comparer baseline et agent, mesurer réussite, WER/CER, latence, abstention et coût par tâche ; contrôler les droits avant appels d'outils. SOV seulement si matériel et droits validés. Succès : résultats par langue, reproductibilité, aucune action hors périmètre lors des tests.
## Meetup afférent
Les agents vocaux comprennent-ils nos accents ? DSI, centres de contact, linguistes ; extension 30 min #28, démo identifiants fictifs.
## Upstream / business
Proposer locale ou tests francophones autorisés après recherche upstream ; Speech AI Assessment / African Language Data Foundation (Data, Applications). Aucun contrat.
## Déduplication et suivi
Recherche code/issues EVA-Bench et date sans résultat, chemin exact absent de main, PR et branches par date sans résultat. Réutiliser #23 #27 #28 sous réserve de lecture ; rattachements proposés #1 à #9. Déduplication non exhaustive.