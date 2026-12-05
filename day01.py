# name = input("Name :")
# years = float(input("Years of experience: "))
# print(f"{name} has {years} years")
totalcount = float(input("Total Scripts Count :"))
passedcount = float(input("Passed Count : "))


if totalcount == 0:
    print("Total count is zero, cannot calculate pass percentage")
else:
    print(f"Failed count is  {totalcount - passedcount:.2f}")
    print(f"Pass percentage is {passedcount/totalcount*100:.2f}%")
    if (passedcount/totalcount*100) >=95:
        print("Release")
    else:
        print("Hold")

