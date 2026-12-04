ip = input("Enter ip address: ")
ipstr = ip.split(".")
flag = False

if len(ipstr)!=4:
    print("Enter correct ip address please")
else:
    first = ipstr[0]
    second = ipstr[1]

    if first == 172 and (second >=16 and second <= 31): 
        flag = True
    elif first == 192 and second == 164:
        flag = True

    if flag:
        print(f"{ip} this is public ip")
    else:
        print(f"{ip} this is private ip")