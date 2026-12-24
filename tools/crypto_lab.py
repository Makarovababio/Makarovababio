#!/usr/bin/env python3
import hashlib
import hmac
import base64
import secrets
import string
import math
import time
import os

VERT = '\033[92m'
CYAN = '\033[96m'
JAUNE = '\033[93m'
ROUGE = '\033[91m'
RESET = '\033[0m'

def deriver_cle(mot_de_passe, sel):
    # PBKDF2 transforme un mot de passe humain en clé cryptographique forte (100 000 tours)
    return hashlib.pbkdf2_hmac('sha256', mot_de_passe.encode('utf-8'), sel, 100000, dklen=64)

def generer_flux_cle(cle_chiffrement, taille):
    flux = bytearray()
    compteur = 0
    while len(flux) < taille:
        bloc = hashlib.sha256(cle_chiffrement + compteur.to_bytes(8, 'big')).digest()
        flux.extend(bloc)
        compteur += 1
    return flux[:taille]

def chiffrer_dechiffrer_fichier():
    print(f"\n{CYAN}--- COFFRE-FORT DE FICHIERS (CHIFFREMENT PBKDF2 + HMAC) ---{RESET}")
    mode = input("1) Chiffrer un fichier  |  2) Déchiffrer un fichier : ")
    chemin = input("👉 Chemin du fichier (ex: secret.txt ou secret.txt.enc) : ").strip()

    if not os.path.isfile(chemin):
        print(f"{ROUGE}[!] Fichier introuvable : {chemin}{RESET}")
        return

    mdp = input("🔑 Entre le mot de passe secret : ")
    if not mdp:
        print(f"{ROUGE}[!] Le mot de passe ne peut pas être vide.{RESET}")
        return

    with open(chemin, "rb") as f:
        donnees = f.read()

    if mode == "1":
        sel = secrets.token_bytes(16)
        cle_maitre = deriver_cle(mdp, sel)
        cle_enc, cle_mac = cle_maitre[:32], cle_maitre[32:]

        flux = generer_flux_cle(cle_enc, len(donnees))
        chiffre = bytes(a ^ b for a, b in zip(donnees, flux))
        signature = hmac.new(cle_mac, sel + chiffre, hashlib.sha256).digest()

        sortie = chemin + ".enc"
        with open(sortie, "wb") as f:
            f.write(sel + signature + chiffre)

        print(f"{VERT}[+] Fichier chiffré avec succès :{RESET} {sortie}")
        print(f"{JAUNE}[INFO] Tu peux maintenant supprimer l'original ({chemin}) pour le protéger.{RESET}")

    elif mode == "2":
        if len(donnees) < 48:
            print(f"{ROUGE}[!] Fichier invalide ou corrompu.{RESET}")
            return

        sel = donnees[:16]
        signature_lue = donnees[16:48]
        chiffre = donnees[48:]

        cle_maitre = deriver_cle(mdp, sel)
        cle_enc, cle_mac = cle_maitre[:32], cle_maitre[32:]

        signature_calculee = hmac.new(cle_mac, sel + chiffre, hashlib.sha256).digest()
        if not hmac.compare_digest(signature_lue, signature_calculee):
            print(f"{ROUGE}[🚨 ACCÈS REFUSÉ] Mot de passe incorrect ou fichier altéré !{RESET}")
            return

        flux = generer_flux_cle(cle_enc, len(chiffre))
        clair = bytes(a ^ b for a, b in zip(chiffre, flux))

        sortie = chemin[:-4] if chemin.endswith(".enc") else chemin + ".dec"
        with open(sortie, "wb") as f:
            f.write(clair)

        print(f"{VERT}[+] Fichier déchiffré avec succès :{RESET} {sortie}")
    else:
        print(f"{ROUGE}Choix invalide.{RESET}")

def simulateur_dictionnaire():
    print(f"\n{CYAN}--- SIMULATEUR D'ATTAQUE PAR DICTIONNAIRE & SALAGE ---{RESET}")
    mdp_cible = input("\n👉 Entre un mot de passe à tester (ex: azerty, admin123, makarov, 123456) : ")
    hash_cible = hashlib.sha256(mdp_cible.encode('utf-8')).hexdigest()
    print(f"{JAUNE}[*] Empreinte SHA-256 volée :{RESET}\n    {hash_cible}")

    dictionnaire = [
        "123456", "password", "12345678", "azerty", "qwerty", "admin", "admin123",
        "root", "toor", "makarov", "Makarov", "termux", "kali", "welcome",
        "iloveyou", "000000", "111111", "soleil", "bonjour", "secret", "pass123"
    ]
    base_mots = list(dictionnaire)
    for m in base_mots:
        for suffixe in ["1", "123", "2024", "2025", "2026", "!"]:
            dictionnaire.append(m + suffixe)

    print(f"\n{CYAN}[1/2] Lancement de l'attaque par dictionnaire ({len(dictionnaire)} combinaisons)...{RESET}")
    debut = time.time()
    trouve = False

    for mot in dictionnaire:
        if hashlib.sha256(mot.encode('utf-8')).hexdigest() == hash_cible:
            duree = (time.time() - debut) * 1000
            print(f"{ROUGE}[🚨 CASSÉ !] Mot de passe retrouvé : '{mot}' en {duree:.2f} ms !{RESET}")
            trouve = True
            break

    if not trouve:
        print(f"{VERT}[+] Échec de l'attaque : mot de passe absent du dictionnaire.{RESET}")

    print(f"\n{CYAN}[2/2] Activation de la défense : Ajout d'un SEL (Salt) aléatoire...{RESET}")
    sel = secrets.token_hex(8)
    hash_sale = hashlib.sha256((sel + mdp_cible).encode('utf-8')).hexdigest()
    print(f"{VERT}[+] Sel généré   :{RESET} {sel}")
    print(f"{VERT}[+] Nouveau Hash :{RESET} {hash_sale}")

def menu_crypto():
    while True:
        print(f"\n{CYAN}=================================================={RESET}")
        print(f"{CYAN}     LABORATOIRE CRYPTOGRAPHIE - MAKAROV          {RESET}")
        print(f"{CYAN}=================================================={RESET}")
        print("1) Hachage (MD5, SHA-256, SHA-512) - Empreinte unique")
        print("2) Encodage / Décodage (Base64 & Hexadécimal)")
        print("3) Chiffrement classique (César - pour comprendre la clé)")
        print("4) Audit & Générateur de mot de passe sécurisé")
        print("5) Simulateur d'attaque par dictionnaire & Salage (Salt)")
        print("6) Coffre-fort : Chiffrer / Déchiffrer un fichier")
        print("0) Quitter")
        print(f"{CYAN}=================================================={RESET}")
        choix = input("👉 Choisis une expérience [0-6] : ")

        if choix == "1":
            texte = input("\nEntre le texte à hacher : ")
            data = texte.encode('utf-8')
            print(f"{VERT}MD5     :{RESET} {hashlib.md5(data).hexdigest()}")
            print(f"{VERT}SHA-256 :{RESET} {hashlib.sha256(data).hexdigest()}")
            print(f"{VERT}SHA-512 :{RESET} {hashlib.sha512(data).hexdigest()}")
        elif choix == "2":
            action = input("\n1) Encoder en Base64/Hex  |  2) Décoder du Base64 : ")
            if action == "1":
                texte = input("Texte à encoder : ")
                print(f"{VERT}Base64 :{RESET} {base64.b64encode(texte.encode('utf-8')).decode('utf-8')}")
                print(f"{VERT}Hex    :{RESET} {texte.encode('utf-8').hex()}")
            elif action == "2":
                b64 = input("Colle le code Base64 : ")
                try:
                    print(f"{VERT}Texte décodé :{RESET} {base64.b64decode(b64).decode('utf-8')}")
                except Exception:
                    print(f"{ROUGE}[!] Code Base64 invalide.{RESET}")
        elif choix == "3":
            texte = input("\nMessage à chiffrer/déchiffrer : ")
            try:
                cle = int(input("Clé secrète (1-25, ex: 3) : "))
                mode = input("1) Chiffrer  |  2) Déchiffrer : ")
                if mode == "2": cle = -cle
                res = "".join(chr((ord(c) - (65 if c.isupper() else 97) + cle) % 26 + (65 if c.isupper() else 97)) if c.isalpha() else c for c in texte)
                print(f"{VERT}Résultat :{RESET} {res}")
            except ValueError:
                print(f"{ROUGE}[!] La clé doit être un nombre.{RESET}")
        elif choix == "4":
            sub = input("\n1) Tester un mot de passe  |  2) Générer un mot de passe fort : ")
            if sub == "1":
                mdp = input("Mot de passe : ")
                pool = (26 if any(c.islower() for c in mdp) else 0) + (26 if any(c.isupper() for c in mdp) else 0) + (10 if any(c.isdigit() for c in mdp) else 0) + (32 if any(c in string.punctuation for c in mdp) else 0)
                entropie = len(mdp) * math.log2(pool) if pool > 0 else 0
                print(f"{VERT}Entropie :{RESET} {entropie:.1f} bits")
            elif sub == "2":
                alphabet = string.ascii_letters + string.digits + "!@#$%^&*"
                print(f"{VERT}Mot de passe fort :{RESET} {''.join(secrets.choice(alphabet) for _ in range(16))}")
        elif choix == "5":
            simulateur_dictionnaire()
        elif choix == "6":
            chiffrer_dechiffrer_fichier()
        elif choix == "0":
            break
        else:
            print(f"{ROUGE}Option invalide.{RESET}")

if __name__ == "__main__":
    menu_crypto()
