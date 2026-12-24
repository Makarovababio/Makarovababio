#!/usr/bin/env python3
import socket
import ssl
import urllib.request
import urllib.error
import sys

# Couleurs terminal
VERT = '\033[92m'
ROUGE = '\033[91m'
JAUNE = '\033[93m'
CYAN = '\033[96m'
RESET = '\033[0m'

def audit_site(cible):
    cible = cible.replace("https://", "").replace("http://", "").split("/")[0].strip()
    if not cible:
        print(f"{ROUGE}[!] Cible invalide.{RESET}")
        return

    print(f"\n{CYAN}=================================================={RESET}")
    print(f"{CYAN}   AUDIT DE SÉCURITÉ & RECON WEB : {cible}{RESET}")
    print(f"{CYAN}=================================================={RESET}")

    # 1. Résolution DNS
    try:
        ip = socket.gethostbyname(cible)
        print(f"{VERT}[+] Adresse IP résolue :{RESET} {ip}")
    except socket.gaierror:
        print(f"{ROUGE}[!] Impossible de résoudre le domaine {cible}.{RESET}")
        return

    # 2. Vérification rapide des ports Web
    ports = [80, 443, 8080, 8443]
    ouverts = []
    for p in ports:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(1.0)
        if s.connect_ex((ip, p)) == 0:
            ouverts.append(str(p))
        s.close()
    print(f"{VERT}[+] Ports Web ouverts    :{RESET} {', '.join(ouverts) if ouverts else 'Aucun'}")

    # 3. Analyse des en-têtes HTTP/HTTPS
    url = f"https://{cible}" if "443" in ouverts else f"http://{cible}"
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE

    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Makarov-Security-Scanner/1.0'})
        with urllib.request.urlopen(req, timeout=5, context=ctx) as resp:
            headers = dict(resp.getheaders())
            print(f"{VERT}[+] Code HTTP          :{RESET} {resp.status}")
            print(f"{VERT}[+] Serveur détecté    :{RESET} {headers.get('Server', 'Masqué')}")
            print(f"{VERT}[+] Propulsé par       :{RESET} {headers.get('X-Powered-By', 'Non divulgué')}")

            print(f"\n{CYAN}--- Vérification des En-têtes de Sécurité ---{RESET}")
            sec_headers = [
                "Strict-Transport-Security",
                "Content-Security-Policy",
                "X-Frame-Options",
                "X-Content-Type-Options",
                "Referrer-Policy"
            ]
            for sh in sec_headers:
                if sh in headers or sh.lower() in [k.lower() for k in headers]:
                    print(f"  {VERT}[OK]{RESET} {sh}")
                else:
                    print(f"  {ROUGE}[MANQUANT]{RESET} {sh}")

    except Exception as e:
        print(f"{ROUGE}[!] Erreur lors de la requête HTTP : {e}{RESET}")
        return

    # 4. Vérification légère de fichiers exposés
    print(f"\n{CYAN}--- Vérification des fichiers sensibles ---{RESET}")
    fichiers = ["/robots.txt", "/.env", "/.git/config", "/sitemap.xml"]
    for f in fichiers:
        try:
            req_f = urllib.request.Request(url + f, headers={'User-Agent': 'Makarov-Security-Scanner/1.0'})
            with urllib.request.urlopen(req_f, timeout=3, context=ctx) as r_f:
                if r_f.status == 200:
                    print(f"  {JAUNE}[TROUVÉ - 200]{RESET} {url}{f}")
        except urllib.error.HTTPError as he:
            if he.code == 403:
                print(f"  {CYAN}[PROTÉGÉ - 403]{RESET} {url}{f}")
        except Exception:
            pass

    print(f"\n{CYAN}=================================================={RESET}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        audit_site(sys.argv[1])
    else:
        domaine = input("👉 Entre le domaine à analyser (ex: example.com) : ")
        audit_site(domaine)
