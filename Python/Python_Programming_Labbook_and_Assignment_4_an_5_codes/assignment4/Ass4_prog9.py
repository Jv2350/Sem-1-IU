# Write a Python program that captures 50 packets using Scapy and counts the number of TCP, UDP and ICMP packets. 
# Display the result as a bar chart and save the capture to a .pcap file.

from scapy.all import sniff, wrpcap, TCP, UDP, ICMP
import matplotlib.pyplot as plt

print("Capturing 50 packets... (generate some traffic, e.g. open a website or ping)")
packets = sniff(count=50)

wrpcap("capture.pcap", packets)

# Count protocols
tcp_count = 0
udp_count = 0
icmp_count = 0

for p in packets:
    if p.haslayer(TCP):
        tcp_count += 1
    elif p.haslayer(UDP):
        udp_count += 1
    elif p.haslayer(ICMP):
        icmp_count += 1

print("TCP :", tcp_count)
print("UDP :", udp_count)
print("ICMP:", icmp_count)

# Bar chart
plt.bar(["TCP", "UDP", "ICMP"], [tcp_count, udp_count, icmp_count],
        color=["blue", "green", "red"])
plt.title("Packet Count by Protocol")
plt.xlabel("Protocol")
plt.ylabel("Number of Packets")
plt.savefig("packet_chart.png")
plt.show()