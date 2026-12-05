print("Day02 Coding (Part b) ")
print('-'*50)
print("Decide a bug's Priority\n")
print("Day02 Coding (Part b) ")
print('-'*50)
print("Decide a bug's Priority\n")

severity= int(input("Choose the bug's severity (1 to 5, where 5 is worst): "))
affected_users= int(input("Number of Users affected: "))

if not 1 <= severity <= 5:
    print("Invalid Severity")
elif affected_users < 0:
    print("Invalid number of users")
elif(severity == 5 or (severity ==4 and affected_users > 100)):
        print( "Priority: P1")
elif (severity == 3 or (severity ==4 and affected_users <=100)):
    print("Priority: P2")
else:
    print("Priority: P3")


