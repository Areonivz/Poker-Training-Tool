import tkinter as tk
from PIL import Image, ImageTk

board_card_width = 50
board_card_height = 100

def import_image(file_path):
    image = Image.open(file_path)
    image = image.resize((board_card_width, board_card_height))
    img = ImageTk.PhotoImage(image)
    return img


class EquityTool(tk.Frame):

    def __init__(self, parent, controlller):
        super().__init__(parent)
        self.titleLabel = tk.Label(self, text="Outs/Equity Poker Training Tool", font=('Arial', 18))
        self.titleLabel.pack()

        self.boardFrame = tk.Frame(self, height=50, width=25)
        self.boardFrame.pack()

        self.boardLabel = tk.Label(self.boardFrame, text="Board", font=('Arial', 14))
        self.boardLabel.pack()
        
        self.card1 = import_image('cards/BACK.png')
        self.card1_label = tk.Label(self.boardFrame, image=self.card1)
        self.card1_label.pack(side='left')

        self.card2 = import_image('cards/BACK.png')
        self.card2_label = tk.Label(self.boardFrame, image=self.card2)
        self.card2_label.pack(side='left')

        self.card3 = import_image('cards/BACK.png')
        self.card3_label = tk.Label(self.boardFrame, image=self.card3)
        self.card3_label.pack(side='left')

        self.playersFrame = tk.Frame(self)
        self.playersFrame.pack()

        self.heroFrame = tk.Frame(self.playersFrame)
        self.heroFrame.pack(padx=10, side='left')

        self.heroLabel = tk.Label(self.heroFrame, text="Hero:", font=('Arial', 12))
        self.heroLabel.pack()

        self.heroCard1 = import_image('cards/BACK.png')
        self.heroCard1_label = tk.Label(self.heroFrame, image=self.heroCard1)
        self.heroCard1_label.pack(side='left')

        self.heroCard2 = import_image('cards/BACK.png')
        self.heroCard2_label = tk.Label(self.heroFrame, image=self.heroCard2)
        self.heroCard2_label.pack(side='left')


        self.villainFrame = tk.Frame(self.playersFrame)
        self.villainFrame.pack(padx=10, side='left')

        self.villainLabel = tk.Label(self.villainFrame, text="Villain:", font=('Arial', 12))
        self.villainLabel.pack()

        self.villainCard1 = import_image('cards/BACK.png')
        self.villainCard1_label = tk.Label(self.villainFrame, image=self.villainCard1)
        self.villainCard1_label.pack(side='left')

        self.villainCard2 = import_image('cards/BACK.png')
        self.villainCard2_label = tk.Label(self.villainFrame, image=self.villainCard2)
        self.villainCard2_label.pack(side='left')


        self.answerFrame = tk.Frame(self)
        self.answerFrame.pack()

        self.outsFrame = tk.Frame(self.answerFrame)
        self.outsFrame.pack(side='left', padx=10)

        self.outsLabel = tk.Label(self.outsFrame, text='Outs: ', font=('Arial', 12))
        self.outsLabel.pack(side='left')

        self.outsTextbox = tk.Text(self.outsFrame, font=('Arial', 12), height=1, width=20)
        self.outsTextbox.pack(side='left')

        self.equityFrame = tk.Frame(self.answerFrame)
        self.equityFrame.pack(side='left')
        
        self.equityLabel = tk.Label(self.equityFrame, text='Equity: ', font=('Arial', 12))
        self.equityLabel.pack(side='left', padx=10)

        self.equityTextbox = tk.Text(self.equityFrame, font=('Arial', 12), height=1, width=20)
        self.equityTextbox.pack(side='left')

        self.answerButton = tk.Button(self, text='Answer', font=('Arial', 12))
        self.answerButton.pack(pady=10)
