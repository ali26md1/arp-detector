from scapy.all import *

arp_table = {}

def process_packet(packet):
    if packet.haslayer(ARP):
        arp_layer = packet[ARP]

        ip = arp_layer.psrc
        mac = arp_layer.hwsrc

        print(f"[ARP] {ip} -> {mac}")

        # Detect spoofing
        if ip in arp_table:
            if arp_table[ip] != mac:
                print("\n[!!!] ARP SPOOFING DETECTED !!!")
                print(f"IP Address: {ip}")
                print(f"Original MAC: {arp_table[ip]}")
                print(f"Fake MAC: {mac}")
                print("-" * 50)
        else:
            arp_table[ip] = mac

print("Starting ARP Spoof Detector...\n")

sniff(filter="arp", prn=process_packet, store=False)