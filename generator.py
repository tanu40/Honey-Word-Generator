import random
import string

def generate_honeywords(password, count=5):
    honeywords = set()
    honeywords.add(password)

    while len(honeywords) < count:
        fake = list(password)

        index = random.randint(0, len(fake) - 1)
        fake[index] = random.choice(string.ascii_letters + string.digits)

        honeywords.add(''.join(fake))

    return list(honeywords)