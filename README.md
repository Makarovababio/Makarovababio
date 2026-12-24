## 🚀 Nouveautés de la version v2.1.0

Première release stable du **Makarov Security Toolkit** pour Termux :

* **Installation en 1 commande (`install.sh`) :** Configuration automatique des dépendances et création de l'alias global `makarov`.
* **Menu interactif centralisé (`makarov.sh` v2.1) :** Navigation rapide entre tous les modules avec gestion Git intégrée.
* **Reconnaissance & Réseau :** Scanner de ports multithread (`fast_scan.py`), scanner Nmap avec génération de rapports Markdown (`scanner.sh` + `generate_report.py`), infos système adaptatives 4G/Wi-Fi (`whoami.sh`).
* **Audit Web & OSINT :** Inspection des en-têtes de sécurité HTTP (`web_audit.py`) et recherche de pseudos multi-plateformes (`osint_recon.py`).
* **Laboratoire Cryptographie (`crypto_lab.py`) :** Hachage SHA-256/512, simulateur d'attaque par dictionnaire & salage, et coffre-fort de chiffrement de fichiers (`PBKDF2` + `HMAC`).
