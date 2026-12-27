"""
Description: This is a portscanner program aimed at learning how it works
@author: Ajay R.
@version: March 2026
"""

import socket
import argparse
import threading

def scan(port, host):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(0.5)
    result = sock.connect_ex((host, port))
    if (result == 0):
        print("Open port: ", port)
    sock.close()

def main():
    parser = argparse.ArgumentParser(description="Port Scanner")
    parser.add_argument("--host", required=True, help="Target IP address")
    parser.add_argument("--start", type=int, default=1, help="Start port")
    parser.add_argument("--end", type=int, default=1024, help="End port")

    args = parser.parse_args()
    print(args.host)   # whatever the user passed after --host

    threads = []

    for port in range(args.start, args.end + 1):
        t = threading.Thread(target=scan, args=(port, args.host))
        t.start()
        threads.append(t)

    for t in threads:
        t.join()    

if __name__ == "__main__":
    main()