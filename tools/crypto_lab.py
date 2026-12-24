#!/usr/bin/env python3
import hashlib
import base64
import secrets
import string
import math

VERT = '\033[92m'
CYAN = '\033[96m'
JAUNE = '\033[93m'
ROUGE = '\033[91m'
RESET = '\033[0m'

def menu_crypto():
    while True:
        print(f"\n{CYAN}=================================================={RESET}")
        print(f"{CYAN}     LABORATOIRE CRYPTOGRAPHIE - MAKAROV          {RESET}")
        print(f"{CYAN}=================================================={RESET}")
        print("1) Hachage (MD5, SHA-256, SHA-512) - Empreinte unique")
        print("2) Encodage / Décodage (Base64 & Hexadécimal)")
        print("3) Chiffrement classique (César - pour comprendre la clé)")
        print("4) Audit & Générateur de mot de passe sécurisé")
        print("0) Quitter")
        print(f"{CYAN}=================================================={RESET}")
        choix = input("👉 Choisis une expérience [0-4] : ")

        if choix == "1":
            texte = input("\nEntre le texte à hacher : ")
            data = texte.encode('utf-8')
            print(f"\n{JAUNE}[INFO] Le hachage est irréversible. Change 1 lettre pour voir :{RESET}")
            print(f"{VERT}MD5     :{RESET} {hashlib.md5(data).hexdigest()}")
            print(f"{VERT}SHA-256 :{RESET} {hashlib.sha256(data).hexdigest()}")
            print(f"{VERT}SHA-512 :{RESET} {hashlib.sha512(data).hexdigest()}")

        elif choix == "2":
            action = input("\n1) Encoder en Base64/Hex  |  2) Décoder du Base64 : ")
            if action == "1":
                texte = input("Texte à encoder : ")
                b64 = base64.b64encode(texte.encode('utf-8')).decode('utf-8')
                hx = texte.encode('utf-8').hex()
                print(f"{VERT}Base64 :{RESET} {b64}")
                print(f"{VERT}Hex    :{RESET} {hx}")
            elif action == "2":
                b64 = input("Colle le code Base64 : ")
                try:
                    clair = base64.b64decode(b64).decode('utf-8')
                    print(f"{VERT}Texte décodé :{RESET} {clair}")
                except Exception:
                    print(f"{ROUGE}[!] Code Base64 invalide.{RESET}")

        elif choix == "3":
            texte = input("\nMessage à chiffrer/déchiffrer : ")
            try:
                cle = int(input("Clé secrète (un nombre entre 1 et 25, ex: 3) : "))
                mode = input("1) Chiffrer  |  2) Déchiffrer : ")
                if mode == "2":
                    cle = -cle
                resultat = ""
                for char in texte:
                    if char.isalpha():
                        base = ord('A') if char.isupper() else ord('a')
                        resultat += chr((ord(char) - base + cle) % 26 + base)
                    else:
                        resultat += char
                print(f"{VERT}Résultat :{RESET} {resultat}")
            except ValueError:
                print(f"{ROUGE}[!] La clé doit être un nombre.{RESET}")

        elif choix == "4":
            sub = input("\n1) Tester un mot de passe  |  2) Générer un mot de passe fort : ")
            if sub == "1":
                mdp = input("Entre un mot de passe à analyser : ")
                pool = 0
                if any(c.islower() for c in mdp): pool += 26
                if any(c.isupper() for c in mdp): pool += 26
                if any(c.isdigit() for c in mdp): pool += 10
                if any(c in string.punctuation for c in mdp): pool += 32
                entropie = len(mdp) * math.log2(pool) if pool > 0 else 0
                print(f"{VERT}Longueur :{RESET} {len(mdp)} caractères | {VERT}Entropie :{RESET} {entropie:.1f} bits")
                if entropie < 40:
                    print(f"{ROUGE}[DANGER] Très faible (cassable en quelques secondes).{RESET}")
                elif entropie < 65:
                    print(f"{JAUNE}[MOYEN] Acceptable pour un compte basique, mais fragile.{RESET}")
                else:
                    print(f"{VERT}[FORT] Très bonne résistance aux attaques par force brute.{RESET}")
            elif sub == "2":
                alphabet = string.ascii_letters + string.digits + "!@#$%^&*"
                mdp_fort = ''.join(secrets.choice(alphabet) for _ in range(16))
                print(f"{VERT}Mot de passe généré (16 car.) :{RESET} {mdp_fort}")

        elif choix == "0":
            break
        else:
            print(f"{ROUGE}Option invalide.{RESET}")

if __name__ == "__main__":
    menu_crypto()
