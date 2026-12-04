# Port Scanning

Port scanning is a technique used to identify open ports, active services, and possible vulnerabilities on a target system. It helps determine which network services are exposed and whether they can be probed further.

## Types of Port Scanning

1. TCP Full Connect Scan
   - Also known as a TCP connect scan.
   - It completes the full three-way handshake: SYN → SYN/ACK → ACK.
   - This scan is reliable but easier to detect because it establishes a full connection.

2. TCP Half Open Scan
   - Also known as a stealth scan.
   - It sends a SYN packet and receives SYN/ACK, then sends an RST to terminate the connection without completing the handshake.
   - This is less noisy and harder to detect than a full connect scan.

## Nmap Scan Types

- `-sT` → TCP connect scan (full connection scan)
- `-sS` → TCP SYN scan (half-open / stealth scan)
- `-sU` → UDP scan
- `-sV` → Service/version detection
- `-sA` → ACK scan
- `-sW` → Window scan
- `-sX` → Xmas scan (sets FIN, PSH, and URG flags)
- `-sM` → TCP Maimon scan
- `-sY` → SCTP INIT scan
- `-sZ` → SCTP COOKIE ECHO scan

### Notes on Some Scans

- `-sX` (Xmas scan): sends TCP packets with FIN, PSH, and URG flags set. This helps detect whether ports are open or closed, especially on systems that do not strictly follow normal TCP behavior.

- `-sA` (ACK scan): helps analyze TCP header information such as TTL and window size. If TTL is less than 64, the port may be considered open; otherwise it may be treated as closed or filtered.

- `-sW` (Window scan): a variant of ACK scanning that uses TCP window behavior. If the window value is non-zero, the port may appear open; if it is zero, it may appear closed.

- `-sU` (UDP scan): if there is no response, the port may be open; if an ICMP response is received, the port is usually closed or filtered.

- `-sY` / `-sZ`: used for SCTP-based scanning and cookie-related checks.

## OS Discovery

Operating system detection can be performed by analyzing TTL values and other TCP/IP behavior. In general:

- Linux systems often use TTL around 64
- Windows systems often use TTL around 128

Nmap provides OS detection options:

- `-O` → detect the target operating system
- `--osscan-limit` → only show results if at least one host matches the scan criteria
- `--osscan-guess` → makes a more aggressive OS guess
- `--max-os-tries 1` → reduces the number of OS detection attempts

Examples:

```bash
nmap -O --osscan-limit certifiedhacker.com
nmap -O --osscan-guess certifiedhacker.com
nmap -O --max-os-tries 1 certifiedhacker.com
```

## Script-based Scanning

Nmap also supports script-based checks:

```bash
nmap --script default certifiedhacker.com
nmap --script=banner certifiedhacker.com
```

These scripts help gather extra information such as service banners, version details, and vulnerability-related indicators.

## Timing and Performance

Nmap includes timing templates that control scan speed and aggressiveness:

| Template | Name | Speed | Typical purpose |
| -------- | ---- | ----- | --------------- |
| `-T0` | Paranoid | Very slow | IDS evasion / very cautious scanning |
| `-T1` | Sneaky | Slow | Slower, less aggressive scanning |
| `-T2` | Polite | Moderate-slow | Reduces network load |
| `-T3` | Normal | Default | Standard scanning |
| `-T4` | Aggressive | Fast | Faster scanning on reliable networks |
| `-T5` | Insane | Very fast | Prioritizes speed over accuracy |

## Summary

Port scanning is a fundamental part of reconnaissance in VAPT. It helps identify live hosts, open ports, active services, and basic operating system characteristics. However, it should be performed ethically and only on systems that are authorized for testing.
