import tkinter as tk
from PIL import Image, ImageTk
from .equity import EquityTool, import_image
from .ev import EvTool


board_card_width = 50
board_card_height = 100

class Client:

    def __init__(self):
        self.root = tk.Tk()

        container = tk.Frame(self.root)  
        container.pack(side = "top", fill = "both", expand = True) 

        self.menubar = tk.Menu(self.root)
        self.menubar.add_command(label="Equity", command=lambda : self.show_frame(EquityTool))
        self.menubar.add_command(label="Expected Value", command= lambda : self.show_frame(EvTool))
        self.root.config(menu=self.menubar)

        self.frames = {}  
 
        for F in (EquityTool, EvTool):
            frame = F(container, self)
            self.frames[F] = frame 

 
        self.show_frame(EvTool)

    def show_frame(self, cont):
        for f in self.frames.values():
            f.pack_forget()

        frame = self.frames[cont]
        frame.pack(fill="both", expand=True)
    

def main():
    c = Client()
    c.root.mainloop()