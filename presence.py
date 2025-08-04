import tkinter as tk
from tkinter import messagebox
from db import get_connection
from lire_serial import lire_donnee
import time

def verifier_presence():
    label_status.config(text="Approche ta carte RFID...")
    fen.update()

    utilisateur = None

    # Étape 1 : Scanner la carte RFID
    while True:
        data = lire_donnee()
        if data and data.startswith("RFID:"):
            rfid_code = data.replace("RFID:", "")
            con = get_connection()
            cur = con.cursor()
            cur.execute("SELECT id, prenom, nom, empreinte_id FROM utilisateurs WHERE rfid = %s", (rfid_code,))
            utilisateur = cur.fetchone()
            con.close()

            if utilisateur:
                label_status.config(text=f"Carte reconnue : {utilisateur[1]} {utilisateur[2]}")
                break
            else:
                label_status.config(text="❌ Carte inconnue.")
                return

    # Étape 2 : Scanner l’empreinte
    label_status.config(text="Place ton doigt pour l'empreinte...")
    fen.update()

    while True:
        data = lire_donnee()
        if data and data.startswith("FINGER:"):
            empreinte_scan = data.replace("FINGER:", "")
            if str(utilisateur[3]) == empreinte_scan:
                enregistrer_presence(utilisateur[0], utilisateur[1], utilisateur[2])
                break
            else:
                label_status.config(text="❌ Empreinte ne correspond pas à la carte.")
                return

def enregistrer_presence(utilisateur_id, prenom, nom):
    try:
        con = get_connection()
        cur = con.cursor()
        cur.execute("INSERT INTO presences (utilisateur_id, date_heure) VALUES (%s, NOW())", (utilisateur_id,))
        con.commit()
        con.close()

        label_status.config(text=f"✅ Présence enregistrée pour {prenom} {nom}.")
        messagebox.showinfo("Succès", f"Bienvenue {prenom} ! Présence validée.")
    except Exception as e:
        messagebox.showerror("Erreur", f"Erreur MySQL : {e}")

# Interface
fen = tk.Tk()
fen.title("📍 Pointage de présence - Double authentification")
fen.geometry("400x200")

tk.Button(fen, text="Lancer le pointage", command=verifier_presence, bg="#007bff", fg="white", height=2).pack(pady=30)

label_status = tk.Label(fen, text="Prêt", fg="green")
label_status.pack()

fen.mainloop()
