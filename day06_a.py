print("Day06 Coding (Part a) ")
print('-'*50)
print("Status Counter\n")


#Rules
# Capital letters and surrounding spaces don't matter: ["Pass", " FAIL "] counts as pass and fail.
# Keys are stored in lowercase.
# If two statuses tie for most common, print the one that appeared first.
# An empty list prints No results and nothing else.


statuses = ["pass", "fail", "pass", "skip", "fail", "pass"]


# Print how many times each status appears, in the order each first appeared, then the most common one.
status_count={}

for status in statuses:
    key_=status.lower().strip()
    if key_ == "":
        continue

    status_count[key_]= status_count.get(key_,0)+1

# print in the order they appeared
for k,v in status_count.items():
    print(f"{k}: {v}")

#print the most common one
highest_count =  sorted(status_count.values(), reverse= True)
most_common = []
for k,v in status_count.items():
    
    if v == highest_count[0]:
        most_common.append(k)

if not most_common:
    print("No results")
else:
    print(f"Most common: {most_common[0]} ({highest_count[0]})")




# statuses = ["  PAss", "   FAIL", "FAIL","pass", "fail", "pass", "skip", " faIL", "            pass"]
# expected output:
# pass: 4
# fail: 4
# skip: 1
# Most common: pass (4)

# statuses = ["Pass", "FaiL    ", " FAIL", "pass", "fail", "pass", "skip", "fail", "pass"]
# expected output:
# pass: 4
# fail: 4
# skip: 1
# Most common: pass (4)

# statuses = ["pass", "fail", "pass", "skip", "fail", "pass"]
# expected output:
# pass: 3
# fail: 2
# skip: 1
# Most common: pass (3)

# statuses = []
# expected output:
# No results

# statuses = [" "]
# expected output:
# No results

# statuses = ["", "pass"]
# expected output:
# pass: 1
# Most common: pass (1)