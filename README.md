# Honeyword Generator Project

A simple Honeyword-based authentication system built in Python.  
This project improves password security by generating fake passwords (honeywords) along with the real password and detecting unauthorized access attempts.

---

## Features

- Generate multiple honeywords (fake passwords)
- Store real and fake passwords together
- Detect honeyword usage during login
- Alert on possible password breach
- JSON-based storage system

---

## Project Structure

honeyword_project/
│
├── generator.py
├── checker.py
├── main.py
├── storage.json
└── images/
    ├── output1.png
    ├── output2.png

---

## How It Works

1. User registers with a password
2. System generates multiple honeywords
3. All passwords are stored together
4. During login:
   - Real password → Login successful
   - Honeyword → Security alert triggered
   - Invalid password → Access denied

---

## How to Run

Run the following command in terminal:

python main.py

---

## Example Output

User registered with honeywords!
Login successful
Honeyword used! Possible breach detected!
Invalid password

---

## Screenshots

![Output1](images/output1.png)
![Output2](images/output2.png)

---

## Tech Stack

- Python
- JSON

---

## Important Notes

- This project is for educational purposes
- Passwords are stored in plain text (not secure for production)
- Can be improved by adding hashing and salting

---

## Future Improvements

- Add password hashing (SHA-256 / bcrypt)
- Add alert logging system
- Build web interface using Flask
- Improve honeyword generation logic

---

## Author

Tanushka Kumbhar
