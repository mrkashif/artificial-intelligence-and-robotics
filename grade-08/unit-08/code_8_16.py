email = input("Email address: ").strip().lower()
if email.count("@") == 1:
    at = email.find("@")
    print("User name:", email[:at])
    print("Domain:", email[at + 1:])
else:
    print("This is not a valid email address.")
