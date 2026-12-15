print("Day06 Coding (Part b) ")
print('-'*50)
print("Compare two builds\n")

# print what's new, what's fixed and what's still failing, each in alphabetical order.
# Expected output


build1 = ["login", "payment", "search", "profile", "login"]
build2 = ["search", "checkout", "profile", "cart", "checkout"]


total_count_01 = 0
total_count_02 = 0
set_01 = set()
set_02 = set()
for i in build1:
    formatted_data= i.lower().strip()    
    if formatted_data == "":
        continue
    else:
        set_01.add(formatted_data)
        total_count_01 +=1

for i in build2:
    formatted_data= i.lower().strip()    
    if formatted_data == "":
        continue
    else:
        set_02.add(formatted_data)
        total_count_02 += 1


# print what's new
new = ", ".join(sorted(set_02-set_01))
if not new:
    print("New failures: none")
else:
    print  (f"New failures: {new}")

# print what's fixed
fixed = ", ".join(sorted(set_01 - set_02))
if not fixed:
    print("Fixed: none")
else:
    print(f"Fixed: {fixed}")


# print what's still failing   
still_failing = ", ".join(sorted(set_02 & set_01))                     
if len(set_02) == 0 or still_failing == "":
    print("Still failing: none")

else:
    print(f"Still failing: {still_failing}")

# failing in either build 
print (f"Failing in either build: {len(set_01 | set_02)}")

# print duplciate entries
diff_01 = total_count_01-len(set_01)
diff_02 = total_count_02-len(set_02)

# if build1 == build2:
#     print(f"Duplicate entries removed: {diff_01}")   
# else: 
print(f"Duplicate entries removed: {diff_01+diff_02}")




# build1 = []
# build2 = ["search", "checkout", "profile", "cart", "checkout"]

# New failures: cart, checkout, profile, search
# Fixed: none
# Still failing: none
# Failing in either build: 4
# Duplicate entries removed: 1





# build1 = ["search", "checkout", "profile", "cart", "checkout"]
# build2 = ["search", "checkout", "profile", "cart", "checkout"]

# New failures: none
# Fixed: none
# Still failing: cart, checkout, profile, search
# Failing in either build: 4
# Duplicate entries removed: 2



# build1 = ["login", " "]
# build2 = ["search", "checkout", "profile", "cart", "checkout"]

# New failures: cart, checkout, profile, search
# Fixed: login
# Still failing: none
# Failing in either build: 5
# Duplicate entries removed: 1


# build1 = ["login"]
# build2 = ["login", ""]

# New failures: none
# Fixed: none
# Still failing: login
# Failing in either build: 1
# Duplicate entries removed: 0


# build1 = ["login", " "]
# build2 = ["search", "checkout", "profile", "cart", "checkout"]


# New failures: cart, checkout, profile, search
# Fixed: login
# Still failing: none
# Failing in either build: 5
# Duplicate entries removed: 1