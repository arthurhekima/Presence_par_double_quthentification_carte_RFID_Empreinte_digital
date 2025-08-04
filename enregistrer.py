import tkinter as tk
from tkinter import messagebox
from db import get_connection
from lire_serial import lire_donnee

rfid_code = None
empreinte_id = None

def scanner_rfid():
    global rfid_code
    label_status.config(text="Approche la carte RFID...")
    fen.update()

    while True:
        data = lire_donnee()
        if data and data.startswith("RFID:"):
            rfid_code = data.replace("RFID:", "")
            label_rfid.config(text=f"Carte lue : {rfid_code}")
            label_status.config(text="Carte RFID scannée.")
            break

def scanner_empreinte():
    global empreinte_id
    label_status.config(text="Place ton doigt sur le capteur...")
    fen.update()

    while True:
        data = lire_donnee()
        if data and data.startswith("FINGER:"):
            empreinte_id = data.replace("FINGER:", "")
            label_empreinte.config(text=f"Empreinte ID : {empreinte_id}")
            label_status.config(text="Empreinte scannée.")
            break

def enregistrer_utilisateur():
    prenom = entry_prenom.get()
    nom = entry_nom.get()
    telephone = entry_tel.get()

    if not (prenom and nom and telephone and rfid_code and empreinte_id):
        messagebox.showwarning("Champs manquants", "Remplis tous les champs et scanne RFID + empreinte.")
        return

    try:
        con = get_connection()
        cur = con.cursor()
        cur.execute("INSERT INTO utilisateurs (prenom, nom, telephone, rfid, empreinte_id) VALUES (%s, %s, %s, %s, %s)",
                    (prenom, nom, telephone, rfid_code, empreinte_id))
        con.commit()
        con.close()
        messagebox.showinfo("Succès", "Utilisateur enregistré avec succès.")
        label_status.config(text="Enregistrement terminé.")
        reset_form()
    except Exception as e:
        messagebox.showerror("Erreur", f"MySQL : {e}")

def reset_form():
    entry_prenom.delete(0, tk.END)
    entry_nom.delete(0, tk.END)
    entry_tel.delete(0, tk.END)
    label_rfid.config(text="Carte : ---")
    label_empreinte.config(text="Empreinte : ---")
    global rfid_code, empreinte_id
    rfid_code = None
    empreinte_id = None
    label_status.config(text="Prêt")

# Interface
fen = tk.Tk()
fen.title("🔐 Enregistrement utilisateur")
fen.geometry("600x600")
fen.configure(bg="#07ecbb")

tk.Label(fen, text="Prénom",font=("Lato", 15, "bold"),bg="#07ecbb",fg="white").pack()
entry_prenom = tk.Entry(fen,font=("Lato", 15, "bold"),bg="#eef1f1",fg="black")
entry_prenom.pack()

tk.Label(fen, text="Nom",font=("Lato", 15, "bold"),bg="#07ecbb",fg="white").pack()
entry_nom = tk.Entry(fen,font=("Lato", 15, "bold"),bg="#f4f8f7",fg="black")
entry_nom.pack()

tk.Label(fen, text="Téléphone",font=("Lato", 15, "bold"),bg="#07ecbb",fg="white").pack()
entry_tel = tk.Entry(fen,font=("Lato", 15, "bold"),bg="#f1f7f5",fg="black")
entry_tel.pack()

tk.Button(fen, text="Scanner carte RFID", command=scanner_rfid, font=("Lato", 15, "bold"),bg="#fa0c0c",fg="white",border=5).pack(pady=10)
label_rfid = tk.Label(fen, text="Carte : ---",fg="blue",bg="#07ecbb",font=("Lato", 15, "bold"))
label_rfid.pack()

tk.Button(fen, text="Scanner empreinte", command=scanner_empreinte, font=("Lato", 15, "bold"),bg="#fa0c0c",fg="white",border=5).pack(pady=10)
label_empreinte = tk.Label(fen, text="Empreinte : ---", fg="blue",bg="#07ecbb",font=("Lato", 15, "bold"))
label_empreinte.pack()

tk.Button(fen, text="✅ Enregistrer", command=enregistrer_utilisateur, font=("Lato", 15, "bold"),bg="#0ccafa",fg="white",border=5).pack(pady=20)

label_status = tk.Label(fen, text="Prêt", fg="blue",bg="#07ecbb",font=("Lato", 15, "bold"))
label_status.pack()

fen.mainloop()
