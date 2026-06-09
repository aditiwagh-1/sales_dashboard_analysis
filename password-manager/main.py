# importing he string and random module in python 
import string, random

# password = dict({})/
password = {}


# load exiting password file
try:
    with open("password.txt", "r") as file:
        for line in file:
            # strip remove the extra space in starting and ending
            # split the website name a nd the password
            website , pwd = line.strip().split(":")
            password[website] = pwd
except:
    pass

def generate_password():
    chars = string.ascii_letters + string.digits + "!@#$%^&*():?><"
    password = "".join(random.choice(chars) for _ in range(8))
    return password

while True:
    print("-------------PERSONAL PASSWORD MANAGER ------------------")    
    print("1. save password")
    print("2. view password")
    print("3. generate password")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice =="1":
        site = input("Enter website: ")
        pwd = input("ENter password: ")

        password[site] = pwd

        with open("password.txt","w") as file:
            file.write(f"{site} : {pwd}\n")

        print("Saved!")

    elif choice =="2":
        if not password:
            print("No data")
        else:
            for site, pwd in password.items():
                print(site,":",pwd)

    elif choice =="3":
        print("Generated password", generate_password())
    
    elif choice =="4":
        print("ok bye :")
        break
    