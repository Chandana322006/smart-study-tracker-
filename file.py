# Online Python compiler (interpreter) to run Python online.
# Write Python 3 code in this online editor and run it.
while True:
    print("1. Add study")
    print("2. View study")
    print("3. search subject")
    print("4. Total hours")
    print("5. Exit")
    choice=int(input("Enter your choice: "))
    if choice==1:
        subject=input("enter the subject")
        hours=int(input("enter the time in hours"))
        date=input("enter the date")
        f=open("study.txt","a")
        f.write(subject + "," + str(hours) + "," + date + "\n")
        f.close()
    elif choice==2:
        f=open("study.txt","r")
        print(f.read())
        f.close()
    elif choice==3:
        subjects=input("enter the subject")
        f=open("study.txt","r")
        found = False
        for line in f:
            data = line.split(",")
            if data[0] == subjects:
                print("Found:", line.strip())
                found = True
        f.close()
        if not found:
            print("Subject not found")
        
    elif choice==4:
        total=0
        f=open("study.txt","r")
        for line in f:
            data = line.split(",")
            total += int(data[1])

        f.close()

        print("Total Hours =", total)
    elif choice==5:
        break
    else:
        print("Invalid choice. Please try again.")
        