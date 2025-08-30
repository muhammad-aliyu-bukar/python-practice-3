#password check
def check_password(pwd):
    if pwd == "bitcoin123":
        print("Access granted")
    else:
        print("Wrong password. Try again.")


check_password("hello")
