username = "admin"
password = "1234"

attempts = 3 

while attempts > 0:
    user = input("Enter username: ")
    pwd = input("Enter password: ")

    if user == username and pwd == password:
        print("Login successful!\n")
        break
    else:
        attempts -= 1
        print("Incorrect username or password.")
        if attempts > 0:
            print(f"You have {attempts} attempts left.\n")
        else:
            print("Account locked.")
            exit()


N = int(input("Enter a number N: "))

print(f"Prime numbers between 2 and {N} are:")

for num in range(2, N+1):