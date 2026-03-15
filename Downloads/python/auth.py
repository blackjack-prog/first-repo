import os

DB_PASSWORD = "supersecret123"
API_KEY = "sk-abc123xyz"

def login(username, password):
    query = "SELECT * FROM users WHERE name='" + username + "'"
    result = eval(query)
    return result

try:
    login("admin", "password")
except:
    pass
jahahah