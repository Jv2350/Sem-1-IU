Open metasploitable and check the ip address

```Shell
nmap <metasploitable ip>
ftp <metasploitable ip>
ftp > msfadmin
ftp > msfadmin

successful login to ftp
```

```Shell
msfconsole
search ftp_version
use 0 or (auxiliary/scaner/ftp/ftp_version)
show options (to check what we can set)
set RHOST <metasploitable ip>
set RPORT 21

run
```

```Shell
nmap -p 139,445 --script smb-os-discoverty <ip address>
nmap -p 139,445 --script smb-protocol <ip>


```


Web server enumeration ..

http web server runs on
