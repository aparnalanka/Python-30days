print("Day05 Coding (Part b) ")
print('-'*50)
print("Failed Test Tracker \n")

failed = ["login", "payment", "search", "profile"]
#print(command)

# command is empty
while True: 
        
    # Take Command from User
    user_input = input("Command: ").lower().strip()
    user_input= user_input.split(" ",1)
    
    command = user_input[0]

    if not command:
        print("Please enter any command ( Show, Add <name> , Fix <name> , quit)")

    # Show the list
    elif command == "show":
        if len(failed) == 0:
            print("No failed tests")
        else:
            for i, test in enumerate(failed, start=1):
                print(f"{i}. {test}")

    # Add the name to the list and print
    elif command  == "add":
        if len(user_input) == 1:
            print("Please give a test name")
        else:
            name = user_input[1].strip()
            if name in failed:
                print(f"{name} is already in the list")
            else:
                failed.append(name)
                print(f"Added: {name}")
                
    # Fix the list (remove the name from the list) and print
    elif command == "fix":
        
        if len(user_input) == 1:
            print("Please give a test name")
        else:
            name = user_input[1].strip()
            if name not in failed:
                print(f"{name} is not in the list")
            else:
                failed.remove(name)
                print(f"Fixed: {name}")      
        

    elif command == "quit":  
        print(f"Remaining failed tests: {len(failed)}")
        break
    else:
        print("Unknown command")




