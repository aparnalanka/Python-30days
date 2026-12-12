print("Day05 Coding (Part c) ")
print('-'*50)
print("Bugs as tuples\n")

bugs = [ ("login crash", 5), ("typo", 1), ("slow search", 3), ("wrong total", 4)]
# bugs = []
# bugs = [("login crash", 2)]
# bugs = [ ("invalid password", -1)]
# bugs = [ ("wrong url", 5), ("wrong url", 1), ("slow search", 2.3), ("wrong total", 4)]
# bugs = [ ("wrong url", 5), ("wrong url", 1), ("slow search", 3.3), ("wrong total", 4)]

# turn each tuple into a line
count = 0
# for i, test in enumerate(bugs, start=1):
for name, severity in bugs:
    print(f"{name} -> severity {severity}")
    if severity >= 3:
        count += 1
# number of serious bugs (severity 3 or more )
print(f"Serious bugs (severity 3 or more): {count}")

#changing the severity of first bug in this tuple

# #test cases:
# Test	Expected
# The list above	The 5 lines of output shown
# Output wording	-> and Serious bugs (severity 3 or more): match exactly
# Severity exactly 3	counts as serious (slow search is included)
# Change the list to []	no bug lines, and Serious bugs (severity 3 or more): 0
# Change the list to one bug with severity 2	one line, serious count 0
# The commented-out line

# Traceback (most recent call last):
#   File "c:\Users\tally\Downloads\Python\venv\Python Developer\day05_c.py", line 42, in <module>
#     tuple_list[1] = 3
#     ~~~~~~~~~~^^^
# TypeError: 'tuple' object does not support item assignment

# explanation : Python rejects it because tuples are immutable i,e. they cannot be changed after creation

# tuple_list = bugs[0] 
# tuple_list[1] = 3

# Another way to change the severity inside list 
# bugs[0] = ("wrong url", 2.5) 
# print(bugs)


