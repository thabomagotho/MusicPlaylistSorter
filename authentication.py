def check_login(username, password):
    """Check whether the supplied credentials are correct."""

    correct_username = "user123"
    correct_password = "Givemetheykey123"

    return username == correct_username and password == correct_password


def login():
    """Allow the user three attempts to log in."""

    attempts = 0

    while attempts < 3:
        username = input("Enter your username: ")
        password = input("Enter your password: ")

        if check_login(username, password):
            print("Login successful!")
            return True

        else:
            attempts += 1
            print("Invalid username or password Please try again.")

            remaining = 3 - attempts
            print(f"Attempts remaining: {remaining}")

    print("You have been locked out for five minutes.")
    return False

