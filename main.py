import tkinter as tk
import subprocess

fen = tk.Tk()
fen.title("Menu principal")
fen.geometry("600x300")
fen.configure(bg="#07ecbb")

def lancer_enregistrement():
    subprocess.Popen(["python3", "enregistrer.py"])

def lancer_presence():
    subprocess.Popen(["python3", "presence.py"])

tk.Button(fen, text="📝 Enregistrer un utilisateur", command=lancer_enregistrement, font=("Lato",15,"bold"),bg="red",fg="white",border=5).pack(pady=20)
tk.Button(fen, text="📍 Suivre la présence", command=lancer_presence, font=("Lato",15,"bold"),bg="red",fg="white",border=5).pack(pady=20)

fen.mainloop()
