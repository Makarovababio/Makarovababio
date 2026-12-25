# 🔰 Makarov Security Toolkit (v2.3)

Boîte à outils modulaire de cybersécurité, reconnaissance réseau, OSINT, cryptographie et défense SOC conçue pour **Termux** (Android).

## 🚀 Installation en une commande

```bash
git clone https://github.com && cd Makarovababio && bash install.sh && source ~/.bashrc
```

## 🛠️ Utilisation

Lance le tableau de bord interactif depuis n'importe où dans Termux :
```bash
makarov
```

### Modules inclus
* **Reconnaissance & Réseau :** `whoami.sh`, `extract-ip.sh`, `fast_scan.py` (scanner de ports multithread), `scanner.sh` (Nmap + export rapport Markdown).
* **Audit Web & OSINT :** `web_audit.py` (inspection des en-têtes HTTP de sécurité et fichiers exposés), `osint_recon.py` (recherche parallèle de pseudos).
* **Cryptographie :** `crypto_lab.py` (hachage SHA-256/512, simulateur d'attaque par dictionnaire & salage, coffre-fort de chiffrement de fichiers PBKDF2 + HMAC).
* **Défense & SOC :** `log_analyzer.py` (détection Brute-Force SSH, SQLi, LFI, XSS) et `firewall_gen.py` (génération automatique de règles UFW / IPTables).
* **Wi-Fi (Android API) :** `wifi-info.sh`, `wifi-info-lite.sh`.
