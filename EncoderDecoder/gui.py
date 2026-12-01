
import lib

import tkinter as tk

partsToDisplay = [] # fills in DoMagic()

WhatToDo = ""  # encrypt or decrypt
TextToBeSaved = "" # want to fill it when DoMagicBtn is pressed, like txttodomagicw = UsersTxtBox.get(), maybe will implement it later


root = tk.Tk()
root.title("ASCII Encoder")




label = tk.Label(root, text="What do you want to do", font=('Arial', 18))
label.pack()

btnsFrame = tk.Frame(root)
btnsFrame.columnconfigure(0, weight=1, minsize=50)
btnsFrame.columnconfigure(1, weight=1, minsize=50)


EncodeBtn = tk.Button(btnsFrame, text="Encrypt", font=('Arial', 18) ,command=lambda: ChangeState("encrypt"))
EncodeBtn.grid(row=0,column=0, sticky=tk.W+tk.E)


DecodeBtn = tk.Button(btnsFrame, text="Decode", font=('Arial', 18) ,command=lambda: ChangeState("decode"))
DecodeBtn.grid(row=0,column=1, sticky=tk.W+tk.E)

btnsFrame.pack(fill='x')


UserChoiceLabel = tk.Label(root, text="You selected:" , font=('Arial', 14))
UserChoiceLabel.pack()



UsersTextTxtBox = tk.Entry(root)
UsersTextTxtBox.pack()


DoMagicBtn = tk.Button(root, text="Do Magic", font=('Arial', 18), command=lambda: DoMagic(WhatToDo, UsersTextTxtBox.get()))
DoMagicBtn.pack()


OutputLabel = tk.Label(root, text="Your output:", font=('Arial', 13))
OutputLabel.pack()



def ChangeState(action):
      global WhatToDo
      if action == "encrypt":
          UserChoiceLabel.config(text="You selected: Encode")
          WhatToDo = "encrypt"
      elif action == "decode":
          UserChoiceLabel.config(text="You selected: Decode")
          WhatToDo = "decode"

def DoMagic(EnOrDecode, ChangeText):
     if EnOrDecode == "encrypt":
          global TextToBeSaved
          partsToDisplay =lib.Backend.Encrypt(ChangeText)
          TextToBeSaved = " ".join(str(value) for value in partsToDisplay)
          OutputLabel.config(text=TextToBeSaved)

     elif EnOrDecode == "decode":
          OutputLabel.config(text="will be added later")


SaveBtn = tk.Button(root, text="Save output" , command=lambda: Save(TextToBeSaved))
SaveBtn.pack()

def Save(ToSave):
    with open('output.txt', 'w') as output:
        output.write(ToSave)



root.mainloop()
