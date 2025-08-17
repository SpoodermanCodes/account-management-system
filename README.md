# 📦 Account Management System (Python + CSV)

A lightweight account management console application built using Python. This micro project supports full CRUD operations—Create, Read, Update, and Delete—on user account records with login, registration, and password reset functionality. All account data is stored in a CSV file.

---

## 📁 Features

- ➕ Create new accounts with account number, name, balance, and timestamp  
- 🔐 User registration, login, and password reset using users.txt  
- 🔍 Search accounts by account number or name  
- ✏️ Update existing account details (name or balance)  
- ❌ Delete accounts with confirmation prompt  
- 📊 Sort accounts by account number  
- 📄 Print all records in a formatted table  
- 🧾 Minimum balance check enforced (₹1000)

---

## 🛠️ Technologies Used

- **Language:** Python 3  
- **Storage:** CSV (accounts.csv)  
- **Authentication File:** Plain-text (users.txt)  
- **Concepts Used:** OOP, File Handling, Exception Handling

---

## 🧱 Data File Structure

### 📄 accounts.csv

| Column Name     | Description                    |
|------------------|--------------------------------|
| `Account Number` | Unique account ID (string)     |
| `Account Name`   | Name of the account holder     |
| `Balance`        | Current balance (must ≥ 1000) |
| `Created At`     | Timestamp of account creation  |

### 🧾 Sample CSV Header

```csv
Account Number,Account Name,Balance,Created At
