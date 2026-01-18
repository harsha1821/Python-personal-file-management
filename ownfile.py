import re
import hashlib
import os

DB_FILE = "ids_and_passes.txt"

def load_db():
    if not os.path.exists(DB_FILE):
        return {}
    with open(DB_FILE, "r") as f:
        return eval(f.read())

def save_db(db):
    with open(DB_FILE, "w") as f:
        f.write(str(db))

def hash_password(p):
    return hashlib.sha256(p.encode()).hexdigest()

def valid_email(mail):
    return re.match(r"^.+@gmail\.com$", mail)

def valid_password(p):
    return re.match(r"(?=^.{8,}$)((?=.*\d)|(?=.*\W))(?=.*[A-Z])(?=.*[a-z]).*$", p)

def signup(db):
    while True:
        mail = input("Enter your gmail: ")
        if valid_email(mail):
            break
        print("Invalid mail")

    if mail in db:
        print("Account already exists")
        return

    while True:
        pwd = input("Create password: ")
        if valid_password(pwd):
            break
        print("Invalid password")

    db[mail] = hash_password(pwd)
    save_db(db)
    print("☑ Account created successfully")

def login(db):
    while True:
        mail = input("Enter your gmail: ")
        if valid_email(mail):
            break
        print("Invalid mail")

    if mail not in db:
        print("No account found")
        return

    while True:
        pwd = input("Enter password: ")
        if hash_password(pwd) == db[mail]:
            break
        print("Wrong password")

    user_file = mail + ".txt"
    if not os.path.exists(user_file):
        open(user_file, "x").close()
        print("☑ User file created")

    file_menu(user_file)

def file_menu(filename):
    while True:
        ch = input("\n1 Read\n2 Write\n3 Append\nOther Exit\n")
        if ch == "1":
            with open(filename, "r") as f:
                print(f.read())
        elif ch == "2":
            data = input("Enter content:\n")
            with open(filename, "w") as f:
                f.write(data + "\n")
            print("☑ Written successfully")
        elif ch == "3":
            data = input("Enter content:\n")
            with open(filename, "a") as f:
                f.write(data + "\n")
            print("☑ Appended successfully")
        else:
            break

def main():
    db = load_db()
    while True:
        choice = input("\n1 Signup\n2 Login\nOther Exit\n")
        if choice == "1":
            signup(db)
        elif choice == "2":
            login(db)
        else:
            break

main()
