print("Day07 Coding (Part c) ")
print('-'*50)
print("Compare two builds\n")

# print what's new, what's fixed and what's still failing, each in alphabetical order.
# Expected output


# build1 = ["login", "payment", "search", "profile", "login"]
# build2 = ["search", "checkout", "profile", "cart", "checkout"]


def clean_build(build):
    result = set()
    for text in build:
        cleaned=text.strip()
        if cleaned == "":
            continue
        else:
            result.add(cleaned.lower())
    return result


def count_entries(build):
    count = 0
    for text in build:
        cleaned=text.strip()
        if cleaned == "":
            continue
        else:
            count+=1
    return count

def format_group(names):
    if not names:
        joined = "none"
    else:
        joined = ", ".join( sorted(names))
        
    return joined

def compare_builds(build1, build2):
    len1 = count_entries(build1)
    len2 = count_entries(build2)
    set1 = clean_build(build1)
    set2 = clean_build(build2)
    after_len1 = len(set1)
    after_len2 = len(set2)
    
    new_failures = format_group(set2 - set1)
    fixed = format_group(set1 - set2)
    still_failing = format_group(set2 & set1)
    failing_in_either = len(set1 | set2)
    duplicate_entries = (len1-after_len1)+(len2-after_len2)
    final_text = (f"New failures: {new_failures}\nFixed: {fixed}\nStill failing: {still_failing}\nFailing in either build: {failing_in_either}\nDuplicate entries removed: {duplicate_entries}")
    return (final_text.splitlines())
    
build1 = ["login", "payment", "search", "profile", "login"]
build2 = ["search", "checkout", "profile", "cart", "checkout"]

B2 = ["search", "checkout", "profile", "cart", "checkout"]
assert clean_build(["Login ", "login", " "]) == {"login"}
assert clean_build([]) == set()
assert count_entries(["Login ", "login", " "]) == 2
assert count_entries([]) ==	0
assert format_group({"b", "a"})	== "a, b"
assert format_group({"login"}) == "login"
assert format_group(set()) == "none"
assert compare_builds(
    ["login", "payment", "search", "profile", "login"],
    ["search", "checkout", "profile", "cart", "checkout"],
) == [
    "New failures: cart, checkout",
    "Fixed: login, payment",
    "Still failing: profile, search",
    "Failing in either build: 6",
    "Duplicate entries removed: 2",
]

assert compare_builds([], []) == [
    "New failures: none",
    "Fixed: none",
    "Still failing: none",
    "Failing in either build: 0",
    "Duplicate entries removed: 0",
]

assert compare_builds([], ["search", "checkout", "profile", "cart", "checkout"]) == [
    "New failures: cart, checkout, profile, search",
    "Fixed: none",
    "Still failing: none",
    "Failing in either build: 4",
    "Duplicate entries removed: 1",
]


# case 4: build 1 has tests, build 2 is empty
assert compare_builds(B2, []) == [
    "New failures: none",
    "Fixed: cart, checkout, profile, search",
    "Still failing: none",
    "Failing in either build: 4",
    "Duplicate entries removed: 1",
]

# case 5: identical builds
assert compare_builds(B2, B2) == [
    "New failures: none",
    "Fixed: none",
    "Still failing: cart, checkout, profile, search",
    "Failing in either build: 4",
    "Duplicate entries removed: 2",
]

# case 6: a blank entry in build 1 (not a duplicate)
assert compare_builds(["login", " "], B2) == [
    "New failures: cart, checkout, profile, search",
    "Fixed: login",
    "Still failing: none",
    "Failing in either build: 5",
    "Duplicate entries removed: 1",
]

# case 7: a blank entry in build 2 (not a duplicate)
assert compare_builds(["login"], ["login", ""]) == [
    "New failures: none",
    "Fixed: none",
    "Still failing: login",
    "Failing in either build: 1",
    "Duplicate entries removed: 0",
]

# case 8: same test with different capitals and spaces
assert compare_builds(["Login ", "login"], B2) == [
    "New failures: cart, checkout, profile, search",
    "Fixed: login",
    "Still failing: none",
    "Failing in either build: 5",
    "Duplicate entries removed: 2",
]

# extra edge cases for the helpers
assert clean_build(["  ", ""]) == set()
assert count_entries(["  ", ""]) == 0
assert count_entries(["a", "a"]) == 2
assert format_group({"login", "cart", "search"}) == "cart, login, search"

print('all tests passed')

for line in compare_builds(build1, build2):
    print(line)