from customtkinter import CTkLabel, CTk, CTkFrame, CTkScrollableFrame, CTkTabview, set_default_color_theme

class Swatch:
    def __init__(self, parent: CTk | CTkFrame | CTkScrollableFrame | CTkTabview, hexcode: str | int, color_name: str = ""):
        if type(hexcode) == int:
            hexcode = str(hexcode, 16)
        if hexcode.startswith("#"):
            self.hex = hexcode
        else:
            self.hex = "#"+hexcode

        self.red = int(self.hex[1:3])
        self.green = int(self.hex[3:5])
        self.blue = int(self.hex[5:7])
        
        if color_name == "":
            self.color_name = "Color"
        else:
            self.color_name = color_name

        if type(parent) == CTkTabview:
            self.frame = CTkFrame(parent.get())
        else:
            self.frame = CTkFrame(parent)

        if self.isLight():
            self.text_color = "#FFFFFF"
        else:
            self.text_color = "#000000"
        
        hexLab = CTkLabel(self.frame, text = self.hex, text_color = self.text_color)
        nameLab = CTkLabel(self.frame, text = self.color_name, text_color = self.text_color)

    def isLight(self) -> bool:
        total_col = self.red + self.green + self.blue
        max_col = 255*3
        light_thresh = max_col/2

        if total_col > light_thresh:
            return True
        else:
            return False