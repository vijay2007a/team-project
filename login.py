def login(username, password):
    users = {"admin": "admin123", "student": "pass123"}
    if users.get(username) == password:
        return "Login successful"
    return "Invalid credentials"


if __name__ == "__main__":
    print(login("admin", "admin123"))
