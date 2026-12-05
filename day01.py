
total_count = int(input("Total Scripts Count :"))
passed_count = int(input("Passed Count : "))

if total_count <= 0:
    print("Total count must be greater than zero")

elif passed_count <0 or passed_count > total_count:
    
    print("Passed count is more than Total Count")
    print("Please enter valid values")
else:
    pass_percentage = (passed_count/total_count)*100 
    print(f"Failed count is  {total_count - passed_count:.2f}")
    print(f"Pass percentage is {pass_percentage:.2f}%")
    if (pass_percentage) >=95:
        print("Release")
    else:
        print("Hold")

