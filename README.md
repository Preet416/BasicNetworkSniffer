# Basic Network Sniffer

## Overview

This project is a Python-based Basic Network Sniffer developed using the Scapy library. It captures network packets and displays useful information such as source IP address, destination IP address, protocol type, packet size, and payload data.

## Features

* Captures live network packets
* Displays Source IP Address
* Displays Destination IP Address
* Identifies Protocol (TCP, UDP, ICMP)
* Displays Packet Length
* Displays Packet Payload
* Logs packet details into a text file

## Technologies Used

* Python
* Scapy

## Installation

1. Clone the repository

```bash
git clone <repository-url>
```

2. Navigate to the project folder

```bash
cd BasicNetworkSniffer
```

3. Create virtual environment

```bash
python -m venv venv
```

4. Activate virtual environment

```bash
venv\Scripts\activate
```

5. Install dependencies

```bash
pip install -r requirements.txt
```

## Run the Program

```bash
python sniffer.py
```

## Output Information

The program displays:

* Source IP
* Destination IP
* Protocol
* Packet Length
* Payload Data
* Timestamp

## Project Structure

BasicNetworkSniffer

├── sniffer.py

├── packet_logs.txt

├── requirements.txt

├── README.md

├── Report.docx

└── screenshots

## Learning Outcomes

* Understanding packet structure
* Understanding network protocols
* Understanding network traffic flow
* Practical use of packet sniffing tools
* Basic network traffic analysis
