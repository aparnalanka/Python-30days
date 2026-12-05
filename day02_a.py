print("Day02 Coding (Part a) ")
print('-'*50)
print("Mix Colors\n")

color_palette = ["red", "blue", "yellow"]
same_color_emoji = {"red": "❤️", "blue": "💙", "yellow": "💛"}

print("Choose the colors: red, blue, yellow")
color1 = input("Enter color1: ").lower().strip()
color2 = input("Enter color2: ").lower().strip()

if color1 not in color_palette:
    print(f"'{color1}' (color1) is not a valid color 😒")
elif color2 not in color_palette:
    print(f"'{color2}' (color2) is not a valid color 😒")
elif color1 == color2:
    print(f"Mixing two {color1} gives you {color1} {same_color_emoji[color1]}")
elif {color1, color2} == {"red", "blue"}:
    print("Purple 💜")
elif {color1, color2} == {"blue", "yellow"}:
    print("Green 💚")
elif {color1, color2} == {"red", "yellow"}:
    print("Orange 🧡")
else:
    print("Unexpected combination")
