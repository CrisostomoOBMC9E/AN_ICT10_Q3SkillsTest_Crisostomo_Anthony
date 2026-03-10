def check_account(username, password):

    has_letter = False
    has_number = False

    for char in password:
        if char.isalpha():
            has_letter = True
        if char.isdigit():
            has_number = True

    if len(username) < 7:
        return "Username must be at least 7 characters."

    elif len(password) < 10:
        return "Password is too simple."

    elif not has_letter or not has_number:
        return "Password is too simple."

    else:
        return "Account signed up!"


# testing in terminal
username = input("Enter username: ")
password = input("Enter password: ")

result = check_account(username, password)
print(result)