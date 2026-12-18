print("Day06 Coding (Part C")

print("-"*50)

print("Bug Lookup\n ")
bugs = {
    "BUG-101": {"title": "login crash", "severity": 5, "status": "open"},
    "BUG-102": {"title": "typo on home page", "severity": 1, "status": "fixed"},
    "BUG-103": {"title": "slow search", "severity": 3, "status": "open"},
    "BUG-104" : {"title": "slow search", "severity": 4},
}

while True:
    user_input=input("Bug id (or quit):")
    open_count = 0
    fixed_count = 0  
    
    parts=user_input.upper().split() 
    if not parts:
        print("Please enter a bug id")   
    else:
        
        user_input=parts 
        if len(user_input) == 1:
            if user_input[0] == "CLOSE":
                print("Please give a bug id")   
            elif user_input[0] == "QUIT":
                for value_ in bugs.values():
                    status = value_.get("status","").lower()
                    if status == "fixed":
                        fixed_count += 1
                    elif status == "open":
                        open_count += 1
                print(f"Total bugs: {len(bugs.keys())}, open: {open_count}, fixed: {fixed_count}")
                break
            else:
                value_ = []
                for i in bugs:
                    if user_input[0] != i:
                        continue
                    elif user_input[0] == i:
                        value_=bugs.get(i)
                        print(f"{i}: {value_.get("title")} (severity {value_.get("severity")}, {value_.get("status")})")
                        break
                if not value_: 
                    print(f"{user_input[0]} not found")
                
                
                    
        
        elif len(user_input) == 2:
            if user_input[0] == "CLOSE":
                for i in bugs:
                    if user_input[1] == i:
                        value_=bugs.get(i)
                        status = value_.get("status","").lower()
                        if status != "":   
                            if value_.get("status") == "fixed":
                                print(f"{i} is already fixed")
                                break
                            else:
                                bugs[i]["status"] = "fixed"
                            
                                print(f"Closed: {i}")
                                break
                        else:
                            print(f"There is no status for the provided {i}")
                            break
                    
                else:
                    print(f"{user_input[1]} not found")
            else:
                # print(f"{user_input[0]} {user_input[1]} not found")
                print("Please enter only the allowed commands : (<bug-id>, close <bug-id>, quit)")
                
        else:
            print("Please enter only the allowed commands : (<bug-id>, close <bug-id>, quit)")



# bugs = {
#     "BUG-101": {"title": "login crash", "severity": 5, "status": "open"},
#     "BUG-102": {"title": "typo on home page", "severity": 1, "status": "fixed"},
#     "BUG-103": {"title": "slow search", "severity": 3, "status": "open"},
# }
# bug-101         → BUG-101: login crash (severity 5, open)
# bug-999         → BUG-999 not found
# close bug-103   → Closed: BUG-103
# close bug-103   → BUG-103 is already fixed
# close bug-102   → BUG-102 is already fixed
# close bug-999   → BUG-999 not found   (the program keeps asking)
# bug-103         → BUG-103: slow search (severity 3, fixed)
# (three spaces)  → Please enter a bug id
# foo bar         → your error message, and the program keeps running
# close bug-101   → Closed: BUG-101
# quit            → Total bugs: 3, open: 0, fixed: 3
    
