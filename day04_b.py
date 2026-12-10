test_name = input("Enter the test name: ")

output = test_name.lower().strip().replace("-"," ").split()

final_output="_".join(output) 
print(final_output)


