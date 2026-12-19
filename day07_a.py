print("Day07 Coding (Part a) ")
print('-'*50)
print("Functions (pass_rate and verdict)\n")


def pass_rate(passed, total):
    
    if total == 0:
        return 0.0
    else:
        return (round((passed/total)*100,2))
        
def verdict(rate):
    if rate >=95:
        return "Release"
    else:
        return "Hold"

assert pass_rate(8,10) == 80.0
assert pass_rate(1,3) == 33.33
assert pass_rate(0,10) == 0.0
assert pass_rate(10,10) == 100.0
assert pass_rate(0,0) == 0.0

assert verdict(95) == "Release"
assert verdict(94.99) == "Hold"
assert verdict(95.01) == "Release"

print('all tests passed')

total_scripts = int(input("Total scripts count: "))
passed_scripts = int(input("Passed scripts count: "))

if total_scripts < 0 or passed_scripts <0:
    print("Counts must not be negative")
else:
    if passed_scripts <= total_scripts:
        rate = pass_rate(passed_scripts, total_scripts)

        print(f"Pass Percentage is: {rate}%")
        print(verdict(rate))

    else:
        print("Passed script count cannot be greater than total count")





