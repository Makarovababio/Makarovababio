#!/data/data/com.termux/files/usr/bin/bash
# ===============================
# Makarov Security Toolkit v2.1
# ===============================
VERSION="2.3"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_DIR="$(dirname "$SCRIPT_DIR")"
TOOLS_DIR="$REPO_DIR/tools"
LOG_DIR="$REPO_DIR/logs"

mkdir -p "$LOG_DIR"

main_menu() {
  clear
  echo "=========================================="
  echo "   🔰 Makarov Security Toolkit v$VERSION"
  echo "=========================================="
  echo "1)  Infos Système & IP (whoami.sh)"
  echo "2)  Géolocalisation IP (extract-ip.sh)"
  echo "3)  Infos Wi-Fi complet (wifi-info.sh)"
  echo "4)  Infos Wi-Fi lite (wifi-info-lite.sh)"
  echo "5)  Scanner Réseau Nmap + Rapport Markdown"
  echo "6)  Détecteur d'intrusion Python (Root)"
  echo "7)  Voir les rapports & logs"
  echo "8)  Gestion Git (Pull / Commit / Push)"
  echo "9)  Mettre à jour Termux"
  echo "10) Audit de Sécurité Web (web_audit.py)"
  echo "11) Laboratoire Cryptographie (crypto_lab.py)"
  echo "12) Scanner de Ports Rapide (fast_scan.py)"
  echo "13) Recherche OSINT Pseudo (osint_recon.py)"
  echo "14) Analyseur de Logs SOC (log_analyzer.py)"
  echo "15) Générateur de Pare-Feu (firewall_gen.py)"
  echo "0)  Quitter"
  echo "=========================================="
  read -rp "👉 Choisis une option [0-15] : " choix
  case "$choix" in
    1) bash "$TOOLS_DIR/whoami.sh" ;;
    2) bash "$TOOLS_DIR/extract-ip.sh" ;;
    3) bash "$TOOLS_DIR/wifi-info.sh" ;;
    4) bash "$TOOLS_DIR/wifi-info-lite.sh" ;;
    5)
       echo "[*] Lancement du scan Nmap avec export XML..."
       IP_LOCALE=$(ip -4 addr show wlan0 2>/dev/null | grep -oP '(?<=inet\s)\d+(\.\d+){3}')
       RESEAU=${IP_LOCALE:+$(echo "$IP_LOCALE" | cut -d'.' -f1-3).0/24}
       read -p "Cible [Défaut: ${RESEAU:-scanme.nmap.org}] : " CIBLE_USER
       CIBLE=${CIBLE_USER:-${RESEAU:-scanme.nmap.org}}
       XML_FILE="$LOG_DIR/scan_$(date +%Y%m%d_%H%M%S).xml"
       MD_FILE="$LOG_DIR/rapport_$(date +%Y%m%d_%H%M%S).md"
       nmap -sV -F "$CIBLE" -oX "$XML_FILE"
       python3 "$TOOLS_DIR/generate_report.py" "$LOG_DIR" "$MD_FILE"
       ;;
    6) python3 "$REPO_DIR/detecteur.py" ;;
    7)
       echo "=== Rapports et logs dans $LOG_DIR ==="
       ls -lh "$LOG_DIR"
       ;;
    8) git_help_menu ;;
    9) bash "$TOOLS_DIR/update-termux.sh" ;;
    10) python3 "$TOOLS_DIR/web_audit.py" ;;
    11) python3 "$TOOLS_DIR/crypto_lab.py" ;;
    12) python3 "$TOOLS_DIR/fast_scan.py" ;;
    13) python3 "$TOOLS_DIR/osint_recon.py" ;;
    14) python3 "$TOOLS_DIR/log_analyzer.py" ;;
    15) python3 "$TOOLS_DIR/firewall_gen.py" ;;
    0) echo "👋 À bientôt !"; exit 0 ;;
    *) echo "❌ Choix invalide." ;;
  esac

  echo
  read -rp "Appuie sur Entrée pour revenir au menu..." _
  main_menu
}

git_help_menu() {
  clear
  echo "=== GIT : Synchronisation depuis $REPO_DIR ==="
  cd "$REPO_DIR" || return
  git status --short
  echo
  echo "1) Pull (récupérer)"
  echo "2) Auto-Push (add -> commit -> push)"
  echo "3) Retour"
  read -rp "Choix Git (1-3) : " g
  case "$g" in
    1) git pull --rebase ;;
    2)
       git add -A
       read -rp "Message de commit [Auto update] : " amsg
       git commit -m "${amsg:-Auto update}" || echo "Rien à committer."
       git push
       ;;
    3) ;;
  esac
}

main_menu
