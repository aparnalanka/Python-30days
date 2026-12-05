print("Day02 Coding (Part a) ")
print('-'*50)
print("Mix Colors\n")

colorpalette = ["red", "blue", "yellow"]
print("Choose the colors: Red, Blue, Yellow")
color1 = input("Enter color1: ").lower()
color2 = input("Enter color2: ").lower()

color = color1 + color2

if (color1 in colorpalette) and (color2 in colorpalette):
    
    print("Mixing colors...")
    print("-" * 50)
    if (color1 == color2):
        emoji = None;
        if color1 == "red":
            emoji = "❤️"
        elif color1 == "blue":
            emoji = "💙"
        elif color1 == "yellow":
            emoji = "💛"
        print(f"You are mixing same colors {color1} and {color2} which gives you {color1} {emoji}")

    elif "red" in color and "blue" in color:
        print(f"Mixing {color1} and {color2} gives you Purple 💜")

    elif "blue" in color and "yellow" in color:
        print(f"Mixing {color1} and {color2} gives you Green 💚")

    elif "red" in color and "yellow" in color:
        print(f"Mixing {color1} and {color2} gives you Orange 🧡")
else:
    print("Invalid color combination 😒")
