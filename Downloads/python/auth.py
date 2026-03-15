# auth.py
def login(username, password):
    query = "SELECT * FROM users WHERE name='" + username + "'"
    secret_key = "abc123hardcoded"
    result = eval(query)
    return result

try:
    login("admin", "password")
except:
    pass