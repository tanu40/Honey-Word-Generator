import json
from generator import generate_honeywords
from checker import login

def register(username, password):
    honeywords = generate_honeywords(password, 6)

    data = {
        "passwords": honeywords,
        "real_index": honeywords.index(password)
    }

    try:
        with open("storage.json", "r") as f:
            db = json.load(f)
    except:
        db = {}

    db[username] = data

    with open("storage.json", "w") as f:
        json.dump(db, f, indent=4)

    print("User registered with honeywords!")

# TEST RUN
register("user1", "secure123")

login("user1", "secure123")
login("user1", "secure124")