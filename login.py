# login featured developed separately
def login(username, password):
    if username == "admin" and password == "1234":
        return "Login Successful"
    else:
        return "Invalid Login"

print(login("admin", "1234"))
