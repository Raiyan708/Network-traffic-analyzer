class Statistics:
    def __init__(self):
        self.total_packets = 0
        self.tcp_packets = 0
        self.udp_packets = 0
        self.icmp_packets = 0
        self.total_data = 0

    def update(self, protocol, size):
        self.total_packets += 1
        self.total_data += size

        if protocol == "TCP":
            self.tcp_packets += 1
        elif protocol == "UDP":
            self.udp_packets += 1
        elif protocol == "ICMP":
            self.icmp_packets += 1

    def display(self):
        print(f"Total Packets: {self.total_packets}")
        print(f"TCP Packets: {self.tcp_packets}")
        print(f"UDP Packets: {self.udp_packets}")
        print(f"ICMP Packets: {self.icmp_packets}")
        print(f"Total Data: {self.total_data} bytes")