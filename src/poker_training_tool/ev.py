import tkinter as tk
from PIL import Image, ImageTk
import asyncio
import requests
import json
from tkinter import messagebox
from tkinter import ttk
from openai import OpenAI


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

            client = OpenAI(
            base_url="http://127.0.0.1:10100/inference/v1", # Note: check `magnitude models show` if your build uses /inference/v1
            api_key="not-needed"
            )

            models = client.models.list()
            for m in models.data:
                print("Available ID:", m.id)

            # 2. Or dynamically grab the Liquid LFM3 ID
            lfm_id = next(m.id for m in models.data if "lfm3" in m.id.lower())

            try:
                response = client.chat.completions.create(
                model=lfm_id, # Replace with your loaded Magnitude model ID
                messages=[
                    {"role": "system", "content": "You are a helpful coding assistant."},
                    {"role": "user", "content": "Write a Python function to check if a number is prime."}
                ]
                )
            except:
                messagebox.showinfo(message="Calling api failed")

            print(response.choices[0].message.content)

        except :
            messagebox.showinfo(title="Error Finding User", message="Error finding user")



        
