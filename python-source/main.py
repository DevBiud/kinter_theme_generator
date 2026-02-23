from pathlib import Path
import customtkinter as ctk
import json

from fun import *

here = Path(__file__).parent.resolve()
config_file = "config.json"
config_path = str(here)+f"/../{config_file}"

try:
    with open(config_path, 'r') as config:
        configs = json.load(config)
except FileNotFoundError:
    print(f"Couldn't find file \"{config_file}\"")
    print(f"Path is: {config_path}")
except json.JSONDecodeError:
    print(f"Couldn't decode \"{config_file}\"")

theme = configs["theme"]
if theme != "":
    ctk.set_default_color_theme(configs["theme"])

# Main-level Functions:
def setMainscreen(window):
    titleLab = ctk.CTkLabel(window, text = "Kinter Theme Generator", font=("times new roman", 24, "bold"))
    hexButt = ctk.CTkButton(window, text = "generate theme from color")
    randButt = ctk.CTkButton(window, text = "generate random theme")

    titleLab.pack(side="top", pady=10)
    randButt.pack(side="bottom", pady=20)
    hexButt.pack(side="bottom", pady=20)

# Initial Window configuration:
window = ctk.CTk()
window.title("TestWin")
window.geometry("500x800")

setMainscreen(window)

window.mainloop()