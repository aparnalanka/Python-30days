
print("Day03 Coding (Part b) ")
print('-'*50)
print("Login Retry\n")

pwd = "test123"

total_attempts = 5
for i in range(1, total_attempts+1):
    user_input = input("Enter Password: ")
    if user_input == pwd:
        print("Successfully Logged in")
        break
    attempts_left = total_attempts - i
    if attempts_left >0:
        print(f"Wrong Password. {attempts_left} attempt(s) left")
    else:
        print("Account locked")