filename = input("Enter file name: ")
ext = filename.split(".")

if len(ext)!=2:
    print("Please enter correct filename")
else:
    match ext[1]:
        case "exe":
            print("This is a executable file")
        case "pdf":
            print("This is a pdf file")
        case "doc":
            print("This is a word doc file")
        case _:
            print("File name unknown")