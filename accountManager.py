import csv
import datetime
import os

class MinimumBalanceException(Exception):
    pass

class Account:
    def __init__(self, acc_no, name, balance, timestamp):
        self.acc_no = acc_no
        self.name = name
        self.balance = balance
        self.timestamp = timestamp

class AccountManager:
    def __init__(self):
        self.accounts = []
        self.filename = "accounts.csv"
        self.load_accounts()

    def load_accounts(self):
        if not os.path.exists(self.filename):
            with open(self.filename, 'w', newline='') as f:
                writer = csv.writer(f)
                writer.writerow(["Account Number", "Account Name", "Balance", "Created At"])
        else:
            with open(self.filename, 'r', newline='') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    acc = Account(row['Account Number'], row['Account Name'], int(row['Balance']), row['Created At'])
                    self.accounts.append(acc)

    def save_accounts(self):
        with open(self.filename, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(["Account Number", "Account Name", "Balance", "Created At"])
            for acc in self.accounts:
                writer.writerow([acc.acc_no, acc.name, acc.balance, acc.timestamp])

    def print_heading(self):
        print("\n" + "-" * 79)
        print(f"{'Account Number':<18}| {'Account Name':<20}| {'Balance':<15}| {'Created At'}")
        print("-" * 79)

    def print_account(self, acc):
        self.print_heading()
        print(f"{acc.acc_no:<18}| {acc.name:<20}| {acc.balance:<15}| {acc.timestamp}")
        print("-" * 79)

    def insert_account(self):
        acc_no = input("Enter new Account Number: ")
        if any(acc.acc_no == acc_no for acc in self.accounts):
            print("⚠️ Account already exists.")
            return
        name = input("Enter Account Name: ")
        try:
            balance = int(input("Enter Balance: "))
            if balance < 1000:
                raise MinimumBalanceException
        except MinimumBalanceException:
            print("⚠️ Minimum balance must be 1000.")
            return
        except ValueError:
            print("⚠️ Invalid balance format.")
            return
        timestamp = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        self.accounts.append(Account(acc_no, name, balance, timestamp))
        self.save_accounts()
        print("✅ Account created successfully.")

    def sort_accounts(self):
        self.accounts.sort(key=lambda x: x.acc_no)
        self.save_accounts()
        print("✅ Accounts sorted by Account Number.")

    def search_account_by_number(self):
        acc_no = input("Enter Account Number to search: ")
        for acc in self.accounts:
            if acc.acc_no == acc_no:
                print("✅ Account Found:")
                self.print_account(acc)
                return
        print("❌ Account not found.")

    def search_account_by_name(self):
        name = input("Enter Account Name to search: ")
        found = False
        self.print_heading()
        for acc in self.accounts:
            if name.lower() in acc.name.lower():
                print(f"{acc.acc_no:<18}| {acc.name:<20}| {acc.balance:<15}| {acc.timestamp}")
                found = True
        if not found:
            print("❌ No account found with that name.")
        else:
            print("-" * 79)

    def update_account(self):
        acc_no = input("Enter Account Number to update: ")
        for acc in self.accounts:
            if acc.acc_no == acc_no:
                print("🔍 Existing Account:")
                self.print_account(acc)
                acc.name = input("Enter new Account Name: ")
                try:
                    new_balance = int(input("Enter new Balance: "))
                    if new_balance < 1000:
                        raise MinimumBalanceException
                    acc.balance = new_balance
                except MinimumBalanceException:
                    print("⚠️ Minimum balance must be 1000.")
                    return
                except ValueError:
                    print("⚠️ Invalid balance format.")
                    return
                self.save_accounts()
                print("✅ Account updated.")
                self.print_account(acc)
                return
        print("❌ Account not found.")

    def delete_account(self):
        acc_no = input("Enter Account Number to delete: ")
        for acc in self.accounts:
            if acc.acc_no == acc_no:
                print("🔍 Account to Delete:")
                self.print_account(acc)
                confirm = input(f"Are you sure you want to delete account {acc_no}? (y/n): ")
                if confirm.lower() == 'y':
                    self.accounts.remove(acc)
                    self.save_accounts()
                    print("✅ Account deleted.")
                else:
                    print("❌ Delete cancelled.")
                return
        print("❌ Account not found.")

    def print_account_file(self):
        print("\n📄 Account File Contents:")
        print("-" * 79)
        try:
            with open(self.filename, 'r', newline='') as f:
                reader = csv.reader(f)
                for i, row in enumerate(reader):
                    if i == 0:
                        print(f"{row[0]:<18}| {row[1]:<20}| {row[2]:<15}| {row[3]}")
                        print("-" * 79)
                    else:
                        print(f"{row[0]:<18}| {row[1]:<20}| {row[2]:<15}| {row[3]}")
        except FileNotFoundError:
            print("(Account file does not exist)")
        print("-" * 79)

def register_user():
    print("📝 Register New User")
    username = input("New Username: ")
    password = input("New Password: ")
    with open("users.txt", 'a') as f:
        f.write(f"{username}|{password}\n")
    print("✅ User registered.\n")

def reset_password():
    username = input("Enter your username: ")
    new_password = input("Enter new password: ")
    updated = False
    if not os.path.exists("users.txt"):
        print("❌ No users registered yet.")
        return
    with open("users.txt", 'r') as f:
        lines = f.readlines()
    with open("users.txt", 'w') as f:
        for line in lines:
            u, p = line.strip().split('|')
            if u == username:
                f.write(f"{username}|{new_password}\n")
                updated = True
            else:
                f.write(line)
    if updated:
        print("🔑 Password reset successful.")
    else:
        print("❌ Username not found.")

def login():
    print("🔐 Login to Account Manager")
    user = input("Username: ")
    pwd = input("Password: ")
    try:
        with open("users.txt", 'r') as f:
            for line in f:
                u, p = line.strip().split('|')
                if u == user and p == pwd:
                    print("✅ Login successful.\n")
                    return True
    except FileNotFoundError:
        print("❌ No users registered yet.")
    print("❌ Access Denied.")
    return False

def menu():
    print("\n📘 Account Management System")
    print("1. Insert an account")
    print("2. Sort records")
    print("3. Search account by number")
    print("4. Update an account")
    print("5. Delete an account")
    print("6. Print account file")
    print("7. Search account by name")
    print("8. End Program")

def main():
    while True:
        print("\n🔵 Welcome to Account System")
        print("1. Register")
        print("2. Login")
        print("3. Forgot Password")
        print("4. Exit")
        choice = input("Enter your choice: ")
        if choice == '1':
            register_user()
        elif choice == '2':
            if login():
                manager = AccountManager()
                while True:
                    menu()
                    try:
                        ch = int(input("Enter your choice: "))
                        if ch == 1:
                            manager.insert_account()
                        elif ch == 2:
                            manager.sort_accounts()
                        elif ch == 3:
                            manager.search_account_by_number()
                        elif ch == 4:
                            manager.update_account()
                        elif ch == 5:
                            manager.delete_account()
                        elif ch == 6:
                            manager.print_account_file()
                        elif ch == 7:
                            manager.search_account_by_name()
                        elif ch == 8:
                            print("👋 Exiting Account Manager.")
                            break
                        else:
                            print("❗Invalid choice.")
                    except ValueError:
                        print("❗Enter a valid number.")
        elif choice == '3':
            reset_password()
        elif choice == '4':
            print("👋 Goodbye!")
            break
        else:
            print("❗Invalid option.")

if __name__ == "__main__":
    main()
