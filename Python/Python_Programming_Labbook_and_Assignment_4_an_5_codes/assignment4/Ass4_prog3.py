# Write a Python program using python-nmap to scan ports 1-100 of 127.0.0.1 and display the 
#open ports with service names. 
 
import nmap

scanner = nmap.PortScanner()
scanner.scan("127.0.0.1", "1-100")

for host in scanner.all_hosts():
    print("Host:", host)
    for proto in scanner[host].all_protocols():
        print("Protocol:", proto)
        for port in sorted(scanner[host][proto].keys()):
            info = scanner[host][proto][port]
            if info["state"] == "open":
                print(f"  Port {port} is open, service: {info['name']}")