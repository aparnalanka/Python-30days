
print("Day04 Coding (Part b) ")
print('-'*50)
print("Test Name Cleaner\n")

test_name = input("Enter the test name: ")

output = test_name.lower().strip().replace("-"," ").split()

final_output="_".join(output) 
print(final_output)


