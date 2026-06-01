from port_scanner import scan_ports
from banner_grabber import grab_banner
from web_scanner import scan_website

print("=== Python Penetration Testing Toolkit ===")

target = input("Enter Target IP or Website: ")

print("\n1. Port Scan")
print("2. Banner Grab")
print("3. Website Scan")

choice = input("\nChoose Option: ")

if choice == "1":
    scan_ports(target)

elif choice == "2":

    port = int(input("Enter Port: "))
    grab_banner(target, port)

elif choice == "3":

    if not target.startswith("http"):
        target = "http://" + target

    scan_website(target)

else:
    print("Invalid Option")