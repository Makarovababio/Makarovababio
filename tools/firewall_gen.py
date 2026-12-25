#!/usr/bin/env python3
import re
import os

VERT = '\033[92m'
CYAN = '\033[96m'
JAUNE = '\033[93m'
ROUGE = '\033[91m'
RESET = '\033[0m'

# Adresses locales à ne jamais bloquer par erreur
WHITELIST_PREFIXES = ("127.", "192.168.", "10.")

def extraire_ips_malveillantes(chemin_log):
    ips = set()
    if not os.path.isfile(chemin_log):
        print(f"{ROUGE}[!] Fichier log introuvable : {chemin_log}{RESET}")
        return []

    motifs_attaque = r"(Failed password|Invalid user|union\s+select|or\s+1=1|\.\./|/\.env|/\.git)"
    with open(chemin_log, "r", errors="ignore") as f:
        for ligne in f:
            if re.search(motifs_attaque, ligne, re.IGNORECASE):
                match = re.search(r"\b(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})\b", ligne)
                if match:
                    ip = match.group(1)
                    if not ip.startswith(WHITELIST_PREFIXES):
                        ips.add(ip)
    return sorted(list(ips))

def generer_regles(ips):
    if not ips:
        print(f"{JAUNE}[!] Aucune IP externe suspecte trouvée à bloquer.{RESET}")
        return

    print(f"\n{CYAN}=================================================={RESET}")
    print(f"{CYAN}     RÈGLES DE PARE-FEU GÉNÉRÉES ({len(ips)} IP)     {RESET}")
    print(f"{CYAN}=================================================={RESET}")

    print(f"\n{VERT}--- 1. Règles UFW (Ubuntu / Debian) ---{RESET}")
    for ip in ips:
        print(f"sudo ufw insert 1 deny from {ip} to any")

    print(f"\n{VERT}--- 2. Règles IPTables (Linux / Kali) ---{RESET}")
    for ip in ips:
        print(f"sudo iptables -I INPUT -s {ip} -j DROP")

    # Export dans un script prêt à l'emploi
    os.makedirs("logs", exist_ok=True)
    script_sortie = "logs/block_attackers.sh"
    with open(script_sortie, "w") as f:
        f.write("#!/bin/bash\n# Script généré automatiquement par Makarov Security Toolkit\n\n")
        for ip in ips:
            f.write(f"iptables -I INPUT -s {ip} -j DROP\n")
        f.write("echo '[+] Toutes les IP malveillantes ont été bloquées.'\n")
    os.chmod(script_sortie, 0o755)

    print(f"\n{CYAN}[+] Script prêt à déployer sauvegardé dans : {VERT}{script_sortie}{RESET}")
    print(f"{CYAN}=================================================={RESET}")

if __name__ == "__main__":
    print(f"\n{CYAN}=== GÉNÉRATEUR DE RÈGLES PARE-FEU (DEFENSE) ==={RESET}")
    print("1) Extraire et bloquer les IP depuis un fichier log (ex: logs/exemple_soc.log)")
    print("2) Entrer manuellement une ou plusieurs adresses IP")
    choix = input("👉 Choix [1-2] : ")

    if choix == "1":
        chemin = input("👉 Chemin du log [Défaut: logs/exemple_soc.log] : ").strip()
        chemin = chemin if chemin else "logs/exemple_soc.log"
        ips_detectees = extraire_ips_malveillantes(chemin)
        generer_regles(ips_detectees)
    elif choix == "2":
        saisie = input("👉 Entre les IP séparées par une virgule (ex: 45.33.32.156, 185.220.101.4) : ")
        ips_manuelles = [ip.strip() for ip in saisie.split(",") if ip.strip()]
        generer_regles(ips_manuelles)
    else:
        print(f"{ROUGE}Choix invalide.{RESET}")
