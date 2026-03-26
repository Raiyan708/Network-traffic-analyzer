# 🚀 Network Traffic Analyzer

A modular, CLI-based network traffic analysis tool built in Python using Scapy to capture, inspect, and analyze real-time network packets.

---

## 📌 Overview

This project simulates a simplified network monitoring system by capturing live packets and extracting meaningful insights such as protocol type, packet size, and communication endpoints. It demonstrates core networking concepts and system design principles used in real-world infrastructure monitoring.

---

## ⚡ Features

* 📡 Real-time packet capture using Scapy
* 🔍 Protocol detection (TCP, UDP, ICMP)
* 🎯 Packet filtering (by protocol, port, IP)
* 📊 Traffic statistics (packet count, total data usage)
* 📝 Logging system for persistent monitoring
* 🧠 Modular architecture (sniffer, analyzer, logger, utils)
* 💻 CLI support for dynamic configuration

---

## 🏗️ Project Structure

```
network-traffic-analyzer/
│
├── main.py
├── sniffer/
├── analyzer/
├── logger/
├── utils/
├── .gitignore
└── README.md
```

---

## ⚙️ Installation

```bash
pip install scapy
```

---

## ▶️ Usage

### Run basic analysis:

```bash
sudo python main.py
```

### Apply filters:

```bash
sudo python main.py --protocol TCP --port 443 --count 50
```

---

## 📊 Example Output

```
[TCP] 192.168.1.10:50500 → 142.250.x.x:443 | Size: 1200

=== Traffic Statistics ===
Total Packets: 20
TCP Packets: 20
UDP Packets: 0
ICMP Packets: 0
Total Data: 15000 bytes
```

---

## 🧠 Key Concepts Demonstrated

* Packet sniffing and inspection
* TCP/IP protocol analysis
* Network traffic filtering
* Logging and observability systems
* Modular software design

---

## 🚀 Future Improvements

* Real-time dashboard (Streamlit / Web UI)
* GeoIP tracking for packet origins
* Intrusion detection system (IDS) features
* Export data to CSV/JSON

---

## 📌 Why This Project Matters

This project mirrors the foundational principles used in large-scale network infrastructure monitoring systems, where real-time traffic analysis and observability are critical for performance, reliability, and security.

---
