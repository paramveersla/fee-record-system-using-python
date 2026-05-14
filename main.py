user = input("what do you want to do view or add: ")
if user == "view":
    view = input("what do you want to view submit or due : ")
    if view == "submit":
        a = open("submit.txt", "r")
        print(a.read())
        a.close()
    elif view == "due":
        a = open("due.txt", "r")
        print(a.read())
        a.close()
    else:
        print("error")
elif user == "add":
    add = input("which student you want to add  submit or due : ")
    if add == "submit":
        name = input("enter student name :  ")
        fees = input("enter student submit fees : ")
        a = open("submit.txt", "a")
        a.write(f"\n{name} : {fees}")
        a.close()
    elif add == "due":
        name = input("enter student name :  ")
        fees = input("enter student due fees : ")
        a = open("due.txt", "a")
        a.write(f"\n{name} : {fees}")
        a.close()
    else:
        print("error")
else:
    print("eroor")
