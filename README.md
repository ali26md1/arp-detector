# Advanced Packet Sniffer + ARP Spoofing Detector

## Project Description

This project is a network security tool developed using Python and Scapy. It captures live network packets and monitors ARP traffic to detect possible ARP spoofing attacks.

---

## Objective

* To capture network packets in real-time
* To analyze ARP protocol behavior
* To detect IP-MAC mismatches indicating spoofing

---

## Tools & Technologies

* Python
* Scapy library
* Npcap (Windows)
* Visual Studio Code

---

## How It Works

* The program listens to ARP packets in the network
* It stores IP and MAC address mappings
* If the same IP appears with a different MAC address, it raises an alert

---

## Features

* Real-time packet sniffing
* ARP monitoring
* Spoofing detection
* Timestamped output
* Log file generation

---

## Output Example

[ARP] 192.168.0.1 → aa:bb:cc:dd:ee:ff

---

## Applications

* Network security monitoring
* Detecting man-in-the-middle attacks
* Educational purposes

---

## Limitations

* Works only in local networks
* Cannot prevent attacks (only detects)
* Requires administrator privileges

---

## Ethical Use

This tool should be used only on authorized networks. Unauthorized use may be illegal.

---

## Conclusion

This project helps in understanding network packet analysis and detecting ARP spoofing attacks using a simple Python-based approach.
