# 🔰 Makarov Security Toolkit

Boîte à outils légère et modulaire de cybersécurité, reconnaissance réseau, OSINT et cryptographie conçue pour **Termux** (Android).

## 🚀 Installation en une commande

```bash
git clone https://github.com && cd Makarovababio && bash install.sh && source ~/.bashrc
```

## 🛠️ Utilisation

Lance le tableau de bord interactif depuis n'importe où dans Termux :
```bash
makarov
```

### Outils inclus
* **Reconnaissance & Réseau :** `whoami.sh`, `extract-ip.sh`, `fast_scan.py` (scanner de ports multithread), `scanner.sh` (Nmap + export rapport Markdown).
* **Audit Web :** `web_audit.py` (inspection des en-têtes HTTP de sécurité, technologies et fichiers exposés).
* **OSINT :** `osint_recon.py` (recherche parallèle de pseudos sur les plateformes publiques).
* **Cryptographie :** `crypto_lab.py` (hachage SHA-256/512, simulateur d'attaque par dictionnaire & salage, coffre-fort de chiffrement de fichiers PBKDF2 + HMAC).
* **Wi-Fi (Android API) :** `wifi-info.sh`, `wifi-info-lite.sh`.
