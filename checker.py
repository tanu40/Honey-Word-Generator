import json

def login(username, entered_password):
    with open("storage.json", "r") as f:
        db = json.load(f)

    if username not in db:
        print("User not found")
        return

    user_data = db[username]
    passwords = user_data["passwords"]
    real_index = user_data["real_index"]

    if entered_password in passwords:
        if passwords.index(entered_password) == real_index:
            print("Login successful ✅")
        else:
            print("⚠️ Honeyword used! Possible breach detected!")
    else:
        print("Invalid password ❌")