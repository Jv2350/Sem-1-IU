#Write a Python program to store student records (roll number, name, marks) in a binary file using fixed-size records. Use seek() and tell() to find the total number of records and to jump directly to a record number entered by the user and display it.
import struct
FILE = "students.dat"
FORMAT = "i20sf" #roll(int), name(20bytes), marks(float)
SIZE = struct.calcsize(FORMAT) #size of 1 record in bytes adding records

n = int(input("How many records to add: "))
with open(FILE,"wb") as f:
    for _ in range(n):
        roll = int(input("Roll no: "))
        name = input("Name: ").encode()[:20]
        marks = float(input("Marks: "))
        f.write(struct.pack(FORMAT,roll,name,marks))
        print("Position after writing ",f.tell())

#reading records
with open(FILE,"rb") as f:
    f.seek(0,2) #move to end-of-file
    total = f.tell() //SIZE #tell() gives file size here
    print("\n Total records: ",total)

    rec_no = int(input("Enter record number to read (1 to %d): "%total))
    f.seek((rec_no -1)*SIZE) #jump straight to that number
    print("Position before reading: ",f.tell())
    roll,name,marks = struct.unpack(FORMAT,f.read(SIZE))
    print("Roll : ",roll)
    print("Name : ",name.decode().strip("\x00"))
    print("Marks : ",marks)
    print("Position after reading: ",f.tell())

    #go back to the begining and read first record
    f.seek(0)
    roll,name,marks = struct.unpack(FORMAT,f.read(SIZE))
    print("\nFirst record : ",roll, name.decode().strip("\x00"),marks)