print("Day02 Coding (Part b) ")
print('-'*50)
print("Decide a bug's Priority\n")

severity= int(input("Choose the bug's severity (1 to 5, where 5 is worst): "))
affectedUsers= int(input("Number of Users affected: "))

if(severity >= 1 and severity <= 5) and affectedUsers>=1:
    if (severity == 5 or (severity ==4 and affectedUsers > 100)):
        print( "Priority: P1")
    elif (severity == 3 or (severity ==4 and affectedUsers <=100)):
        print("Priority: P2")
    else:
        print("Priority: P3")

else:
    print("Invalid Severity")
