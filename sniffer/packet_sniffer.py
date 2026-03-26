from scapy.all import sniff
from analyzer.statistics import Statistics
from logger.logger import setup_logger
from utils.helpers import extract_packet_info, apply_filters

# Initialize global components
stats = Statistics()
logger = setup_logger()


def process_packet(packet, filters=None):
    """
    Process each captured packet:
    - Extract useful information
    - Apply filters
    - Update statistics
    - Log output
    """

    # Extract packet details
    info = extract_packet_info(packet)

    # Ignore non-IP packets
    if info is None:
        return

    protocol, src_ip, src_port, dst_ip, dst_port, size = info

    # Apply filters (if any)
    if filters and not apply_filters(protocol, src_ip, dst_ip, src_port, dst_port, filters):
        return

    # Update statistics
    stats.update(protocol, size)

    # Format output
    log_message = f"[{protocol}] {src_ip}:{src_port} → {dst_ip}:{dst_port} | Size: {size}"

    # Print to console
    print(log_message)

    # Log to file
    logger.info(log_message)


def start_sniffing(packet_count=20, filters=None, interface=None):
    """
    Start packet sniffing

    :param packet_count: Number of packets to capture
    :param filters: Dictionary of filters (protocol, port, ip)
    :param interface: Network interface (optional)
    """

    print("📡 Capturing network packets...\n")

    sniff(
        iface=interface,
        prn=lambda packet: process_packet(packet, filters),
        count=packet_count,
        store=False  # Prevent storing packets in memory (efficient)
    )

    # Display final statistics
    print("\n=== Traffic Statistics ===")
    stats.display()