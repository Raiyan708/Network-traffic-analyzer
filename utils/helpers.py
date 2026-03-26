from scapy.layers.inet import IP, TCP, UDP, ICMP


def extract_packet_info(packet):
    """
    Extract relevant information from a packet

    Returns:
        (protocol, src_ip, src_port, dst_ip, dst_port, size)
        OR None if packet is not IP-based
    """

    # Ignore non-IP packets
    if IP not in packet:
        return None

    src_ip = packet[IP].src
    dst_ip = packet[IP].dst
    size = len(packet)

    protocol = "OTHER"
    src_port = "-"
    dst_port = "-"

    # Detect protocol and ports
    if TCP in packet:
        protocol = "TCP"
        src_port = packet[TCP].sport
        dst_port = packet[TCP].dport

    elif UDP in packet:
        protocol = "UDP"
        src_port = packet[UDP].sport
        dst_port = packet[UDP].dport

    elif ICMP in packet:
        protocol = "ICMP"

    return protocol, src_ip, src_port, dst_ip, dst_port, size


def apply_filters(protocol, src_ip, dst_ip, src_port, dst_port, filters):
    """
    Apply filtering rules to packet data

    :param protocol: Packet protocol (TCP/UDP/ICMP)
    :param src_ip: Source IP address
    :param dst_ip: Destination IP address
    :param src_port: Source port
    :param dst_port: Destination port
    :param filters: Dictionary containing filter criteria
    """

    if not filters:
        return True

    # Filter by protocol
    if filters.get("protocol"):
        if protocol != filters["protocol"]:
            return False

    # Filter by port (check both source and destination)
    if filters.get("port"):
        if src_port != filters["port"] and dst_port != filters["port"]:
            return False

    # Filter by IP (check both source and destination)
    if filters.get("ip"):
        if src_ip != filters["ip"] and dst_ip != filters["ip"]:
            return False

    return True