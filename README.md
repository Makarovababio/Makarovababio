# 🔰 Makarov Security Toolkit

Boîte à outils légère et modulaire de cybersécurité, reconnaissance réseau et cryptographie conçue pour **Termux** (Android).

## 🚀 Installation rapide

```bash
pkg update && pkg upgrade -y
pkg install git python nmap curl netcat-openbsd jq -y
git clone https://github.com
cd Makarovababio
chmod +x tools/*.sh tools/*.py
```

## 🛠️ Utilisation

Lance le menu principal interactif :
```bash
bash tools/makarov.sh
```

### Outils inclus
* **Reconnaissance & Réseau :** `whoami.sh`, `extract-ip.sh`, `fast_scan.py` (scanner multithread), `scanner.sh` (Nmap + rapport Markdown).
* **Audit Web :** `web_audit.py` (analyse des en-têtes HTTP de sécurité, technologies et fichiers exposés).
* **Cryptographie & Sécurité :** `crypto_lab.py` (hachage SHA-256/512, simulateur d'attaque par dictionnaire et salage, coffre-fort de chiffrement de fichiers PBKDF2 + HMAC).
* **Wi-Fi (Android API) :** `wifi-info.sh`, `wifi-info-lite.sh`.
