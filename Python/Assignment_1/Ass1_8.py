#write a python program using function to simulate a basic n/w port scanning system.  Execute the nmap command and use its output to function.  Maintain a dictionary containing port numbers and their common services. Identify whether each port is commonly associate with a service. Display the open ports and their corresponding services. Classify ports as common, sensitive or unknown. for this use the output if nmap command

import subprocess
#dictionary containing common ports and services
services = {21: "FTP",22: "SSH",23: "TELNET",25: "SMTP", 53:"DNS",80: "HTTP",110: "POP3", 143: "HTTPS", 3389: "RDP", 5432: "posgressSQL"}

#Funtion to run nmap
def run_nmap(target):
    command = ["nmap","-sT", target]
    try:
        result = subprocess.run(command, capture_output=True, text=True)
        return result.stdout
    except FileNotFoundError:
        print("Nmap is not installed or not available in PATH.")
        return ""

#Funtion to extract open ports from nmap output
def extract_open_ports(nmap_output):
    open_ports =[]
    for line in nmap_output.splitlines():
        if "/" in line:
            parts = line.split()
        if len(parts)>=3 and parts[1] == "open":
            port_number = parts[0].split("/")[0]
            if port_number.isdigit():
                open_ports.append(int(port_number))
        return open_ports

#function to clasify the port

def classify_port(port):
    sensitive_ports = [21,22,23,25,3306, 3389]
    if port in sensitive_ports:
        return "Sensitive"
    elif port in services:
        return "Common"
    else:
        return "Unknown"

#funtion to display the scan result
def display_results(open_ports):
    print("\nOpen Ports and Services")
    print("_" * 50)
    if not open_ports:
        print("No open ports found.")
        return
    for port in open_ports:
        if port in services:
            service =services[port]
        else:
            service = "Unknown Service"
        category = classify_port(port)
        print(f"Port: {port:<6} Service: {service:<15} Category: {category}")

#Main Program
target = input("enter Ip address or hostname: ")
print("\n Running Nmap scan....")
nmap_output = run_nmap(target)
if nmap_output :
    print("\nNmap Output")
    print("=" * 60)
    print(nmap_output)
    open_ports = extract_open_ports(nmap_output)
    display_results(open_ports)