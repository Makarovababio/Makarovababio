#!/data/data/com.termux/files/usr/bin/bash

VERT='\033[0;32m'
CYAN='\033[0;36m'
NC='\033[0m'

echo -e "${CYAN}==================================================${NC}"
echo -e "${VERT}   INSTALLATION DE MAKAROV SECURITY TOOLKIT       ${NC}"
echo -e "${CYAN}==================================================${NC}"

echo "[1/3] Installation des dépendances Termux..."
pkg update -y
pkg install git python nmap curl netcat-openbsd jq -y

echo "[2/3] Attribution des permissions d'exécution..."
chmod +x *.sh *.py tools/*.sh tools/*.py 2>/dev/null

echo "[3/3] Configuration du raccourci 'makarov'..."
REPO_PATH="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
if ! grep -q "alias makarov=" ~/.bashrc 2>/dev/null; then
    echo "alias makarov=\"bash $REPO_PATH/tools/makarov.sh\"" >> ~/.bashrc
fi

echo -e "${VERT}[+] Installation terminée avec succès !${NC}"
echo -e "${CYAN}[*] Tape 'source ~/.bashrc' puis 'makarov' pour démarrer.${NC}"
