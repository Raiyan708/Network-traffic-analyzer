import argparse
from sniffer.packet_sniffer import start_sniffing


def parse_arguments():
    parser = argparse.ArgumentParser(
        description="Network Traffic Analyzer - Capture and analyze network packets"
    )

    parser.add_argument(
        "--protocol",
        type=str,
        choices=["TCP", "UDP", "ICMP"],
        help="Filter by protocol (TCP, UDP, ICMP)",
    )

    parser.add_argument(
        "--port",
        type=int,
        help="Filter by port (e.g., 80, 443)",
    )

    parser.add_argument(
        "--ip",
        type=str,
        help="Filter by IP address",
    )

    parser.add_argument(
        "--count",
        type=int,
        default=20,
        help="Number of packets to capture (default: 20)",
    )

    return parser.parse_args()


if __name__ == "__main__":
    args = parse_arguments()

    # Build filters dictionary
    filters = {
        "protocol": args.protocol,
        "port": args.port,
        "ip": args.ip,
    }

    print("🚀 Starting Network Traffic Analyzer...")
    print(f"Applied Filters: {filters}")
    print(f"Packet Count: {args.count}\n")

    # Start sniffing
    start_sniffing(packet_count=20, filters=None)