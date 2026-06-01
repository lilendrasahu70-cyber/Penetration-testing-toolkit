import socket

def grab_banner(target, port):

    try:
        sock = socket.socket()
        sock.settimeout(2)

        sock.connect((target, port))

        banner = sock.recv(1024)

        print(f"\nBanner on Port {port}:")
        print(banner.decode())

        sock.close()

    except:
        print(f"No banner found on port {port}")