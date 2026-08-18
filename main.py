print("=== IP Port Scan Detector ===")

connections = {}

PORT_LIMIT = 4


def analyze_connection(ip, port):
    if ip not in connections:
        connections[ip] = []

    if port not in connections[ip]:
        connections[ip].append(port)

    print(f"[LOG] {ip} attempted connection to port {port}")

    unique_ports = set(connections[ip])

    if len(unique_ports) >= PORT_LIMIT:
        print("[ALERT] Possible port scan detected!")
        print(f"[ALERT] Suspicious IP: {ip}")
        print(f"[ALERT] Ports accessed: {sorted(unique_ports)}")


events = [
    ("192.168.1.10", 80),
    ("192.168.1.10", 443),
    ("192.168.1.10", 22),
    ("192.168.1.10", 21),
    ("192.168.1.10", 8080),
]

for ip, port in events:
    analyze_connection(ip, port)
