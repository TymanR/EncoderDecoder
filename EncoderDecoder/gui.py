


import tkinter as tk


root = tk.Tk()
root.title("ASCII Encoder")




label = tk.Label(root, text="What do you want to do", font=('Arial', 18))
label.pack()

btnsFrame = tk.Frame(root)
btnsFrame.columnconfigure(0, weight=1, minsize=50)
btnsFrame.columnconfigure(1, weight=1, minsize=50)


EncodeBtn = tk.Button(btnsFrame, text="Encode", font=('Arial', 18) ,command=lambda: ChangeState("encode"))
EncodeBtn.grid(row=0,column=0, sticky=tk.W+tk.E)


DecodeBtn = tk.Button(btnsFrame, text="Decode", font=('Arial', 18) ,command=lambda: ChangeState("decode"))
DecodeBtn.grid(row=0,column=1, sticky=tk.W+tk.E)

btnsFrame.pack(fill='x')


UserChoiceLabel = tk.Label(root, text="" , font=('Arial', 14))
UserChoiceLabel.pack()

def ChangeState(action):
      if action == "encode":
          UserChoiceLabel.config(text="You selected: Encode")
      elif action == "decode":
          UserChoiceLabel.config(text="You selected: Decode")















root.mainloop()
