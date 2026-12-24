#!/usr/bin/env python3
import socket
import concurrent.futures
import sys
from datetime import datetime

VERT = '\033[92m'
CYAN = '\033[96m'
JAUNE = '\033[93m'
ROUGE = '\033[91m'
RESET = '\033[0m'

PORTS_COURANTS = {
    21: "FTP", 22: "SSH", 23: "Telnet", 25: "SMTP", 53: "DNS",
    80: "HTTP", 110: "POP3", 143: "IMAP", 443: "HTTPS", 445: "SMB",
    3306: "MySQL", 3389: "RDP", 5432: "PostgreSQL", 8080: "HTTP-Proxy", 8443: "HTTPS-Alt"
}

def scanner_port(ip, port):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(1.0)
            if s.connect_ex((ip, port)) == 0:
                service = PORTS_COURANTS.get(port, "Inconnu")
                banniere = ""
                try:
                    s.sendall(b"HEAD / HTTP/1.0\r\n\r\n")
                    banniere = s.recv(64).decode('utf-8', errors='ignore').split('\n')[0].strip()
                except Exception:
                    pass
                return (port, service, banniere)
    except Exception:
        pass
    return None

def lancer_scan(cible):
    cible = cible.replace("https://", "").replace("http://", "").split("/")[0].strip()
    try:
        ip = socket.gethostbyname(cible)
    except socket.gaierror:
        print(f"{ROUGE}[!] Impossible de résoudre : {cible}{RESET}")
        return

    print(f"\n{CYAN}=================================================={RESET}")
    print(f"{CYAN}   SCANNER DE PORTS MULTITHREAD : {cible} ({ip}){RESET}")
    print(f"{CYAN}=================================================={RESET}")
    debut = datetime.now()

    ports_a_tester = sorted(list(set(list(PORTS_COURANTS.keys()) + list(range(1, 1025)))))
    ouverts = []

    with concurrent.futures.ThreadPoolExecutor(max_workers=50) as executor:
        futures = [executor.submit(scanner_port, ip, p) for p in ports_a_tester]
        for future in concurrent.futures.as_completed(futures):
            res = future.result()
            if res:
                ouverts.append(res)
                info_ban = f" -> {JAUNE}{res[2]}{RESET}" if res[2] else ""
                print(f"  {VERT}[OUVERT]{RESET} Port {res[0]:<5} ({res[1]}){info_ban}")

    duree = (datetime.now() - debut).total_seconds()
    print(f"\n{CYAN}[+] Scan terminé en {duree:.2f}s ({len(ouverts)} port(s) ouvert(s)).{RESET}")
    print(f"{CYAN}=================================================={RESET}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        lancer_scan(sys.argv[1])
    else:
        cible_user = input("👉 Cible à scanner (ex: scanme.nmap.org) : ")
        lancer_scan(cible_user)
