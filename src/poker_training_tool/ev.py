import tkinter as tk
from PIL import Image, ImageTk
import asyncio
import requests
import json
from tkinter import messagebox
from tkinter import ttk


class EvTool(tk.Frame):

    def __init__(self, parent, controller):
        super().__init__(parent)

        self.titleLabel = tk.Label(self,text="Ev Calculator Tool", font=('Arial', 16))
        self.titleLabel.pack()

        self.usernameLabel = tk.Label(self, text="Username", font=('Arial', 14))
        self.usernameLabel.pack(pady=10)
        
        self.answerTextBox = tk.Text(self, height=2, font=('Arial', 14))
        self.answerTextBox.pack(pady=5)

        self.sendButton = tk.Button(self, text="find", font=('Arial', 12), command=self.findUser)
        self.sendButton.pack(pady=10)

        self.listBox = ttk.Combobox(self)
        self.listBox.set("Select a game")

        

    def findUser(self):
        username = self.answerTextBox.get(1.0, tk.END).strip('\n')

        if username == "":
            messagebox.showinfo(title="Error Finding User", message="Username Field Cant be Empty")
            return

        try:
            res =  requests.get(f'https://api.chess.com/pub/player/{username}/games/2026/12', headers = {
                "user-agent": "my-app"
            })
            games_info = res.json()

            games_url = [x["url"] for x in games_info["games"]]

            self.listBox["values"] = games_url
            self.listBox["state"] = "readonly"
            self.listBox.pack()

        except :
            messagebox.showinfo(title="Error Finding User", message="Error finding user")



        
