# Kiro Crew — confidentialité des données locales des agents
Veille : 2026-12-04. Avis mainteneur publié 2026-12-03. Projet kirodotdev/KiroCrew, AWS, international.
## Sources primaires
- https://github.com/kirodotdev/KiroCrew/security/advisories/GHSA-5q82-hvvc-5gj3 (reconsultée le 4 décembre)
- https://github.com/kirodotdev/KiroCrew/releases/tag/0.9.0 (référence de version, SHA non vérifié)
## Ce qui change
CVE-2026-144226 / GHSA-5q82-hvvc-5gj3, CWE-276, CVSS 3.1 5,5. Versions antérieures à 0.9.0 affectées ; première version corrigée 0.9.0. Sur macOS/Linux, un autre compte local pouvait lire certains magasins de données de l'agent. Confidentialité affectée, pas de modification de fichiers établie. Le mainteneur recommande la mise à jour puis un démarrage pour restreindre les magasins existants ; contrôler aussi les chemins personnalisés et copies, envisager rotation des secrets. Exploitation active non confirmée.
## Classification et droits
Logiciel d'orchestration, OSAID sans objet. Licence logicielle du tag et SHA complet non vérifiés.
## Intérêt pour l’Afrique francophone
Postes partagés, environnements de formation et serveurs d'ingénierie : intégrer les données persistées au périmètre de sécurité.
## Action OSEF
Extension AI Trust & Operations : inventaire des magasins, permissions, propriétaires, rétention, secrets, preuves de mise à jour.
## Lab à construire
VM Linux isolée, deux comptes fictifs non privilégiés, données factices, version approuvée. Inventorier, mettre à jour, initialiser, contrôler les permissions et refus de lecture, vérifier copies et sauvegardes, produire un rapport expurgé. Succès : refus de lecture pour le second compte dans les scénarios testés, aucun secret réel, reproductibilité ; aucune garantie générale.
## Meetup afférent
Où vos agents IA stockent-ils les données ? RSSI, DevSecOps, SRE ; extension 20 min #21, démonstration défensive sur fichiers fictifs.
## Upstream / business
Respecter le canal privé AWS Security, aucun ticket public de vulnérabilité. AI Trust & Operations / Continuous Compliance Engineering (Security, Platform), aucun contrat.
## Déduplication et suivi
Recherche code/issues Kiro Crew et date sans résultat ; chemin exact absent de main, recherche PR et branche par date sans résultat. Rapprocher #21 #26 ; rattachements proposés #4 #5 #7 #8 #9. Déduplication non exhaustive des branches. Aucun incident client ni test OSEF confirmé.