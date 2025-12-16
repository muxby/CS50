import sys
import random
from pyfiglet import Figlet

figlet = Figlet()
fonts = figlet.getFonts()

if len(sys.argv) == 1:
    font = random.choice(fonts)
elif len(sys.argv) == 3 and (sys.argv[1] == "-f" or sys.argv[1] == "--font"):
    font = sys.argv[2]
    if font not in fonts:
        sys.exit("Invalid usage")
else:
    sys.exit("Invalid usage")

figlet.setFont(font=font)
s = input("Input: ")
print("Output:")
print(figlet.renderText(s))
