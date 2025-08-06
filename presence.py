import tkinter as tk
from tkinter import messagebox, ttk
from db import get_connection
from lire_serial import lire_donnee
import datetime
import threading

def verifier_presence():
    utilisateur = None
    label_status.config(text="📡 Approche ta carte RFID...")
    fen.update()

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
    label_status.config(text="👉 Place ton doigt pour l'empreinte...")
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
        maintenant = datetime.datetime.now()
        date_du_jour = maintenant.date()

        con = get_connection()
        cur = con.cursor()

        # Vérifie s'il y a déjà une ligne pour aujourd'hui
        cur.execute("""
            SELECT id, heure_entree, heure_sortie FROM presences 
            WHERE utilisateur_id = %s AND date = %s
        """, (utilisateur_id, date_du_jour))
        ligne = cur.fetchone()

        if ligne:
            if ligne[2] is None:
                cur.execute("""
                    UPDATE presences SET heure_sortie = %s WHERE id = %s
                """, (maintenant, ligne[0]))
                con.commit()
                label_status.config(text=f"🔁 Sortie enregistrée pour {prenom} {nom}")
                ajouter_ligne_tableau(prenom, nom, ligne[1], maintenant.time())
            else:
                label_status.config(text=f"⚠️ Déjà pointé aujourd’hui.")
        else:
            cur.execute("""
                INSERT INTO presences (utilisateur_id, date, heure_entree) 
                VALUES (%s, %s, %s)
            """, (utilisateur_id, date_du_jour, maintenant))
            con.commit()
            label_status.config(text=f"✅ Entrée enregistrée pour {prenom} {nom}")
            ajouter_ligne_tableau(prenom, nom, maintenant.time(), '')

        con.close()

    except Exception as e:
        messagebox.showerror("Erreur", f"Erreur MySQL : {e}")

def ajouter_ligne_tableau(prenom, nom, entree, sortie):
    tableau.insert("", "end", values=(prenom, nom, entree, sortie))

def boucle_presence():
    while True:
        verifier_presence()

# === Interface ===
fen = tk.Tk()
fen.title("📍 Pointage de présence - Double authentification")
fen.geometry("600x400")

label_status = tk.Label(fen, text="⏳ Initialisation...", fg="blue", font=("Arial", 12))
label_status.pack(pady=10)

# === Tableau des présences ===
tableau = ttk.Treeview(fen, columns=("prenom", "nom", "entrée", "sortie"), show="headings")
tableau.heading("prenom", text="Prénom")
tableau.heading("nom", text="Nom")
tableau.heading("entrée", text="Heure d'entrée")
tableau.heading("sortie", text="Heure de sortie")
tableau.pack(fill="both", expand=True, padx=20, pady=10)

# Lancement de la boucle dans un thread pour ne pas bloquer l’interface
thread = threading.Thread(target=boucle_presence, daemon=True)
thread.start()

fen.mainloop()
