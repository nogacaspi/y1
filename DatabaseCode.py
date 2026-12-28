import sqlite3
from pathlib import Path


connection = sqlite3.connect(
    str(Path(__file__).parent / "WebsiteDatabase.db")
)

connection.execute("""
    CREATE TABLE IF NOT EXISTS user (
        id INTEGER PRIMARY KEY,
        username TEXT UNIQUE NOT NULL,
        age INTEGER NOT NULL,
        email TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL
    )
""")

connection.commit()

def get_email():
    domains = ["gmail.com", "outlook.com", "hotmail.com", "yahoo.com"]
    extensions = (".org", ".edu", ".net", ".ac.il", ".org.il")

    email = input("Enter your email: ").strip().lower()

    while email.count("@") != 1 or email.split("@")[0] == "" or " " in email or ( email.split("@")[1] not in domains and not email.split("@")[1].endswith(extensions) ):
        email = input("Enter a valid email: ").strip().lower()

    return email

def get_profile(email):
    row = connection.execute("SELECT id, username, age, email FROM user WHERE email = ?", (email,)).fetchone()

    if row is None:
        return None

    return {"username": row[1],"age": row[2],"email": row[3]}

def signup():
    email = get_email()

    emailcheck = connection.execute("SELECT email FROM user WHERE email = (?)", (email,)).fetchone()

    #If email is in Database
    if emailcheck is not None:
        passcheck = connection.execute("SELECT password FROM user WHERE email = (?)", (email,)).fetchone()
        username = get_profile(email)["username"]
        while True:
            password = input("An account with that email already exists, please enter the password: ")
            
            if password == passcheck[0]:
                print(f"Welcome back {username}, Have fun in the website")
                break
            else:
                print("Incorrect password.")

    #If email not in database  
    else:
        while True:
                username = input("Enter your username: ").strip()
        
                try:
                    float(username)
                    print("Please enter a valid username.")
                    continue
                except ValueError:
                    pass
        
                if username == "":
                    print("Username cannot be empty.")
                    continue
                namecheck = connection.execute("SELECT username FROM user WHERE username = ?",(username,)).fetchone()
                if namecheck is not None:
                        print("That username is already taken.")
                else:
                    break
        
        while True:
            try:
                age = int(input("Enter your age: "))

                if 0 < age <= 120:
                    break

                print("Please enter a valid age.")

            except ValueError:
                print("Please enter a number.")
        
        print("""- Be at least 8 characters long
        - Contain at least one special character (e.g. !, @, #, $)
        - Not be a common or easily guessed password
        - Be unique and not used on other websites""")
        password = input("Enter your password : ")

        special = "!@#$%^&*()-_+=?"
        while len(password) < 8 or not any(char in special for char in password):
            password = input("Please enter a proper password: ")

        connection.execute("INSERT INTO user (username, age, email, password) VALUES (?,?,?,?)", (username, age, email, password))
        connection.commit()
        print(f"Account created. Welcome, {username}!")

def login():
    email = get_email()
    
    emailcheck = connection.execute("SELECT email FROM user WHERE email = (?)", (email,)).fetchone()

    #If email is in Database
    if emailcheck is not None:
        password = input("Enter your password : ")
        passcheck = connection.execute("SELECT password FROM user WHERE email = (?)", (email,)).fetchone()
        username = get_profile(email)["username"]
        if password == passcheck[0]:
            print(f"Welcome back {username}, Have fun in the website")
        else:
            print("Incorrect password.")

    #If email not in Database
    else:
        print("Account does not exist.")



while True:
    print("\n1. Sign up")
    print("2. Log in")
    print("3. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        signup()

    elif choice == "2":
        login()

    elif choice == "3":
        break

    else:
        print("Invalid option.")



connection.close()