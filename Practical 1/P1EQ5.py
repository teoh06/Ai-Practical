def password_check(password):
    if len(password) < 8:
        return False

    if not password.isalnum():
        return False

    has_upper = False

    for ch in password:
        if ch.isupper():
            has_upper = True
            break

    return has_upper


password = input("Create a password: ")

if password_check(password):
    print("Good password")
else:
    print("Bad password")