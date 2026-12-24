#!/data/data/com.termux/files/usr/bin/bash

echo "============================================="
echo "   SCANNER DE SÉCURITÉ AUTOMATIQUE (NMAP)    "
echo "============================================="

if ! command -v nmap &> /dev/null; then
    echo "[!] Nmap n'est pas installé. Installation en cours..."
    pkg install nmap -y
fi

IP_LOCALE=$(ip -4 addr show wlan0 2>/dev/null | grep -oP '(?<=inet\s)\d+(\.\d+){3}')

if [ -z "$IP_LOCALE" ]; then
    read -p "[?] Wi-Fi non détecté. Entre la cible (ex: 192.168.1.0/24 ou scanme.nmap.org) : " CIBLE
else
    RESEAU=$(echo "$IP_LOCALE" | cut -d'.' -f1-3).0/24
    echo "[*] Réseau Wi-Fi détecté : $RESEAU"
    read -p "[?] Appuie sur Entrée pour scanner $RESEAU (ou tape une autre cible) : " CIBLE_USER
    CIBLE=${CIBLE_USER:-$RESEAU}
fi

FICHIER_RAPPORT="rapport_$(date +%Y%m%d_%H%M%S).txt"
echo "[*] Analyse de $CIBLE en cours..."

nmap -sV -F "$CIBLE" -oN "$FICHIER_RAPPORT"

echo "[+] Scan terminé !"
echo "[+] Rapport enregistré dans : $FICHIER_RAPPORT"
