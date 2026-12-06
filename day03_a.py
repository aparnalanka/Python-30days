
print("Day03 Coding (Part a) ")
print('-'*50)
print("Test Result Counter\n")

accepted_input = ["pass", "fail", "done"]


pass_count=0
fail_count=0
while True:

    user_input=input("Enter result (pass/fail/done): ").lower().strip()
    if user_input not in accepted_input:
        print("Enter pass, fail or done")
    
    elif user_input == "pass":
        pass_count += 1
        
    elif user_input == "fail":
        fail_count += 1
    
    elif user_input == "done":
        total_count = pass_count + fail_count
        if  total_count == 0:
            print("No results entered")
            
        else:
            print(f"Total: {total_count}")
            print(f"Passed: {pass_count}")
            print(f"Failed: {fail_count}")
            print(f"Pass Percentage: {pass_count/(total_count)*100:.2f}%")
         
        break   

