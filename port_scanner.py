
import socket

def scan_ports(target):

    print(f"\nScanning Target: {target}\n")

    try:
        target_ip = socket.gethostbyname(target)
    except socket.gaierror:
        print("Unable to resolve host. Check the target and try again.")
        return

    print(f"Resolved target to {target_ip}. Scanning ports 1-1024...")

    for port in range(1, 1025):
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.5)
        try:
            result = sock.connect_ex((target_ip, port))
            if result == 0:
                print(f"Port {port} is OPEN")
                with open("report.txt", "a") as file:
                 file.write("Data Here\n")
            else:
                print(f"Scanning port {port}/1024...", end="\r", flush=True)
        finally:
            sock.close()
    

    print("\nScan complete.")
    