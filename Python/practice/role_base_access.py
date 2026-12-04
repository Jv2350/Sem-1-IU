users = {"jayesh":"admin", "jay":"manager", "yash":"user"}

username = input("Enter username: ").lower().strip(" ")
authencation = input("Are you authenticated(Yes/No)?: ").lower().strip(" ")

if username not in users:
    print("Access denied: Username not found")
elif authencation == "no":
    print("Access denied: User not authenticated")
elif authencation == "yes":
    role = users[username]

    match role:
        case "admin":
            print("Access Granted: full system access")
        case  "manager":
            print("Access Restriected: Only management level access")
        case "user":
            print("Access restricted: only user level access")
        case _:
            print("Access denied: Inavlid role")

else:
    print("Access Denied: Invalid authentication")