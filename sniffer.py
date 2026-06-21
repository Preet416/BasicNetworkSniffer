from scapy.all import sniff
from scapy.layers.inet import IP, TCP, UDP, ICMP
from datetime import datetime

PACKET_COUNT = 0


def process_packet(packet):
    global PACKET_COUNT
    PACKET_COUNT += 1

    print("\n" + "=" * 70)
    print(f"Packet #{PACKET_COUNT}")

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print("Time:", timestamp)

    if packet.haslayer(IP):

        source_ip = packet[IP].src
        destination_ip = packet[IP].dst

        print("Source IP      :", source_ip)
        print("Destination IP :", destination_ip)

        protocol = "OTHER"

        if packet.haslayer(TCP):
            protocol = "TCP"

        elif packet.haslayer(UDP):
            protocol = "UDP"

        elif packet.haslayer(ICMP):
            protocol = "ICMP"

        print("Protocol       :", protocol)
        print("Packet Length  :", len(packet), "bytes")

        try:
            payload = bytes(packet.payload).decode(
                "utf-8",
                errors="ignore"
            )

            if payload.strip():
                print("\nPayload:")
                print(payload[:300])

        except:
            pass

        with open("packet_logs.txt", "a", encoding="utf-8") as logfile:

            logfile.write("\n" + "=" * 70 + "\n")
            logfile.write(f"Packet #{PACKET_COUNT}\n")
            logfile.write(f"Time: {timestamp}\n")
            logfile.write(f"Source IP: {source_ip}\n")
            logfile.write(f"Destination IP: {destination_ip}\n")
            logfile.write(f"Protocol: {protocol}\n")
            logfile.write(f"Packet Length: {len(packet)} bytes\n")


print("=" * 70)
print("Basic Network Sniffer Started")
print("Press CTRL + C to Stop")
print("=" * 70)

sniff(
    prn=process_packet,
    store=False
)