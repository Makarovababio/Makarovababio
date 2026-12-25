#!/usr/bin/env python3
import re
import os
from collections import Counter

VERT = '\033[92m'
CYAN = '\033[96m'
JAUNE = '\033[93m'
ROUGE = '\033[91m'
RESET = '\033[0m'

SIGNATURES_WEB = {
    "Injection SQL (SQLi)": r"(union\s+select|or\s+1=1|select\s+.*\s+from|drop\s+table|--|%27)",
    "Traversée de répertoires (LFI)": r"(\.\./\.\./|/etc/passwd|win\.ini)",
    "Cross-Site Scripting (XSS)": r"(<script>|javascript:|onerror=|onload=)",
    "Scan de fichiers sensibles": r"(/\.env|/\.git|/wp-admin|/phpmyadmin|/admin)"
}

def generer_log_test(chemin="logs/exemple_soc.log"):
    os.makedirs(os.path.dirname(chemin), exist_ok=True)
    lignes = [
        "Dec 25 10:12:01 serveur sshd[1021]: Accepted publickey for admin from 192.168.1.10 port 54321 ssh2",
        "Dec 25 10:14:05 serveur sshd[1025]: Failed password for root from 45.33.32.156 port 41234 ssh2",
        "Dec 25 10:14:07 serveur sshd[1025]: Failed password for root from 45.33.32.156 port 41235 ssh2",
        "Dec 25 10:14:09 serveur sshd[1025]: Failed password for invalid user admin from 45.33.32.156 port 41236 ssh2",
        "Dec 25 10:14:11 serveur sshd[1025]: Failed password for root from 45.33.32.156 port 41237 ssh2",
        "185.220.101.4 - - [25/Dec/2026:10:15:12 +0000] \"GET /index.php?id=1%27%20OR%201=1-- HTTP/1.1\" 200 1420",
        "185.220.101.4 - - [25/Dec/2026:10:15:15 +0000] \"GET /../../etc/passwd HTTP/1.1\" 403 312",
        "91.132.147.22 - - [25/Dec/2026:10:16:01 +0000] \"GET /.env HTTP/1.1\" 404 198",
        "192.168.1.15 - - [25/Dec/2026:10:18:44 +0000] \"GET /accueil.html HTTP/1.1\" 200 5120"
    ]
    with open(chemin, "w") as f:
        f.write("\n".join(lignes) + "\n")
    print(f"{VERT}[+] Fichier de log d'entraînement généré :{RESET} {chemin}")
    return chemin

def analyser_logs(chemin):
    if not os.path.isfile(chemin):
        print(f"{ROUGE}[!] Fichier introuvable : {chemin}{RESET}")
        return

    print(f"\n{CYAN}=================================================={RESET}")
    print(f"{CYAN}     ANALYSEUR DE LOGS & DÉTECTION SOC            {RESET}")
    print(f"{CYAN}=================================================={RESET}")
    print(f"[*] Fichier analysé : {chemin}\n")

    echecs_ssh = Counter()
    alertes_web = []

    with open(chemin, "r", errors="ignore") as f:
        for num_ligne, ligne in enumerate(f, 1):
            # 1. Détection Brute-Force SSH
            if "Failed password" in ligne or "Invalid user" in ligne:
                ip_match = re.search(r"from\s+(\d+\.\d+\.\d+\.\d+)", ligne)
                if ip_match:
                    echecs_ssh[ip_match.group(1)] += 1

            # 2. Détection Attaques Web
            for type_attaque, regex in SIGNATURES_WEB.items():
                if re.search(regex, ligne, re.IGNORECASE):
                    ip_web = re.search(r"^(\d+\.\d+\.\d+\.\d+)", ligne)
                    ip_src = ip_web.group(1) if ip_web else "IP inconnue"
                    alertes_web.append((num_ligne, ip_src, type_attaque, ligne.strip()))

    # Affichage du rapport
    print(f"{CYAN}--- 1. Détection Brute-Force SSH ---{RESET}")
    if echecs_ssh:
        for ip, count in echecs_ssh.most_common():
            niveau = ROUGE if count >= 3 else JAUNE
            print(f"  {niveau}[ALERTE]{RESET} IP {ip:<15} : {count} tentative(s) échouée(s)")
    else:
        print(f"  {VERT}[OK] Aucune tentative brute-force détectée.{RESET}")

    print(f"\n{CYAN}--- 2. Détection d'Attaques Web (HTTP) ---{RESET}")
    if alertes_web:
        for num, ip, attaque, extrait in alertes_web:
            print(f"  {ROUGE}[LIGNE {num}]{RESET} {attaque} depuis {JAUNE}{ip}{RESET}")
            print(f"      Trace : {extrait[:85]}...")
    else:
        print(f"  {VERT}[OK] Aucun motif d'attaque web détecté.{RESET}")

    print(f"\n{CYAN}=================================================={RESET}")

if __name__ == "__main__":
    print("\n1) Analyser un fichier log existant")
    print("2) Générer et analyser un log d'entraînement (Mode SOC)")
    choix = input("👉 Choix [1-2] : ")
    if choix == "2":
        fichier = generer_log_test()
        analyser_logs(fichier)
    else:
        chemin = input("👉 Chemin du fichier log : ").strip()
        analyser_logs(chemin)
