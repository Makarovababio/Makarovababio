#!/usr/bin/env python3
import urllib.request
import urllib.error
import concurrent.futures
import sys

VERT = '\033[92m'
CYAN = '\033[96m'
JAUNE = '\033[93m'
ROUGE = '\033[91m'
RESET = '\033[0m'

PLATEFORMES = {
    "GitHub": "https://github.com{}",
    "Reddit": "https://reddit.com{}",
    "GitLab": "https://gitlab.com{}",
    "Dev.to": "https://dev.to{}",
    "Medium": "https://medium.com@{}",
    "Pinterest": "https://pinterest.com{}/",
    "SoundCloud": "https://soundcloud.com{}",
    "Vimeo": "https://vimeo.com{}",
    "Wikipedia": "https://wikipedia.org:{}"
}

def verifier_profil(plateforme, url_modele, pseudo):
    url = url_modele.format(pseudo)
    req = urllib.request.Request(
        url,
        headers={'User-Agent': 'Mozilla/5.0 (Linux; Android 13) AppleWebKit/537.36'}
    )
    try:
        with urllib.request.urlopen(req, timeout=5) as resp:
            if resp.status == 200:
                return (plateforme, url, True)
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return (plateforme, url, False)
    except Exception:
        pass
    return (plateforme, url, None)

def lancer_osint(pseudo):
    pseudo = pseudo.strip().lstrip("@")
    if not pseudo:
        print(f"{ROUGE}[!] Pseudo invalide.{RESET}")
        return

    print(f"\n{CYAN}=================================================={RESET}")
    print(f"{CYAN}     RECONNAISSANCE OSINT PSEUDO : {pseudo}{RESET}")
    print(f"{CYAN}=================================================={RESET}")
    trouves = 0

    with concurrent.futures.ThreadPoolExecutor(max_workers=10) as executor:
        futures = [
            executor.submit(verifier_profil, nom, url, pseudo)
            for nom, url in PLATEFORMES.items()
        ]
        for future in concurrent.futures.as_completed(futures):
            nom, url, statut = future.result()
            if statut is True:
                trouves += 1
                print(f"  {VERT}[TROUVÉ]{RESET} {nom:<12} : {url}")
            elif statut is False:
                print(f"  {ROUGE}[ABSENT]{RESET} {nom:<12}")
            else:
                print(f"  {JAUNE}[INCONNU]{RESET} {nom:<12} (Timeout ou blocage)")

    print(f"\n{CYAN}[+] Recherche terminée : {trouves} profil(s) public(s) détecté(s).{RESET}")
    print(f"{CYAN}=================================================={RESET}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        lancer_osint(sys.argv[1])
    else:
        cible = input("👉 Entre le pseudo à rechercher (ex: Makarovababio) : ")
        lancer_osint(cible)
