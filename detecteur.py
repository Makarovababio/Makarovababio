import os
import sys
from scapy.all import sniff, DNS, IP, TCP, get_if_list

print("==================================================")
print("     LANCEMENT DU DÉTECTEUR D'INTRUSION PYTHON    ")
print("==================================================")

if os.geteuid() != 0:
    print("[!] ERREUR : Ce script nécessite les droits ROOT (su) sur Termux.")
    print("[*] Lance-le avec : sudo python detecteur.py (si ton téléphone est rooté).")
    sys.exit(1)

interfaces = get_if_list()
iface_cible = "wlan0" if "wlan0" in interfaces else ("eth0" if "eth0" in interfaces else interfaces[0])

PORTS_SENSIBLES = [21, 22, 23, 80, 443, 445, 3389, 8080]

def analyser_paquet(paquet):
    if not paquet.haslayer(IP):
        return

    ip_source = paquet[IP].src

    if paquet.haslayer(DNS) and paquet[DNS].opcode == 0 and paquet[DNS].qd:
        site_demande = paquet[DNS].qd.qname.decode('utf-8', errors='ignore')
        print(f"[ALERTE DNS] {ip_source} -> {site_demande}")

    elif paquet.haslayer(TCP):
        ip_destination = paquet[IP].dst
        port_destination = paquet[TCP].dport
        if port_destination in PORTS_SENSIBLES:
            print(f"[FLUX TCP] {ip_source} -> {ip_destination}:{port_destination}")

print(f"[*] Surveillance active sur l'interface : {iface_cible} (Ctrl+C pour arrêter)")
sniff(iface=iface_cible, prn=analyser_paquet, store=0)
