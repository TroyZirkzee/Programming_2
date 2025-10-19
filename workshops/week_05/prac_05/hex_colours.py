"""
CP1404/CP5632 Practical
hex colours in a dictionary
"""

COLOUR_TO_HEX = {"absolute zero": "#0048ba", "acid green": "#b0bf1a", "alice blue": "#f0f8ff", "bittersweet": "#fe6f5e",
                 "blue green": "#0d98ba", "byzantine": "#bd33a4", "cadmium orange": "#ed872d", "citron": "#9fa91f",
                 "dark violet": "#9400d3", "light sea green": "#20b2aa"}

colours = COLOUR_TO_HEX.keys()
print("Valid colours are:")
print(f", ".join(colours).strip())

colour = input("Colour: ").lower()
while colour != "":
    try:
        print(colour, "is", COLOUR_TO_HEX[colour])
    except KeyError:
        print("Invalid colour")
    colour = input("Colour: ").lower()
