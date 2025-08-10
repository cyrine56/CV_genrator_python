import tkinter as tk  # Import de la bibliothèque pour créer l'interface graphique
from tkinter import messagebox  # Pour afficher des messages (popup)
import json  # Pour enregistrer les données sous forme de fichier JSON
import os  # Pour gérer les dossiers et fichiers
from tkinter import filedialog  # Pour ouvrir la boîte de sélection de fichiers
import shutil  # Pour copier le fichier



# === Fonction pour uploader une photo ===
def upload_photo():
    filepath = filedialog.askopenfilename(
        title="Choisir une photo",
        filetypes=[("Images", "*.png;*.jpg;*.jpeg")]
    )
    if filepath:
        os.makedirs("static", exist_ok=True)
        shutil.copy(filepath, "static/pdp.png")
        messagebox.showinfo("Photo ajoutée", "📸 La photo a été ajoutée avec succès !")

# === Fonction pour enregistrer les données dans un fichier JSON ===
def save_data():
    # On récupère les valeurs entrées par l'utilisateur dans les champs
    data = {
        "name": name_entry.get(),
        "title": title_entry.get(),
        "email": email_entry.get(),
        "phone": phone_entry.get(),
        "linkedin": linkedin_entry.get(),
        "github": github_entry.get(),
        "summary": summary_text.get("1.0", tk.END).strip(),
        "skills": skills_text.get("1.0", tk.END).strip().split("\n"),
        "education": education_text.get("1.0", tk.END).strip().split("\n"),
        "experiences": experiences_text.get("1.0", tk.END).strip().split("\n"),
        "photo": os.path.basename(photo_path) if photo_path else ""  # Ajout ici 📸
    }


    # On crée le dossier 'data' s'il n'existe pas encore
    os.makedirs("data", exist_ok=True)

    # On enregistre les données dans le fichier JSON
    with open("data/cv_data.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

    # On affiche un message de confirmation
    messagebox.showinfo("Succès ✅", "Les données ont été enregistrées !")

# === Création de la fenêtre principale ===
root = tk.Tk()  # Initialise l'application
root.title("CV Generator - by Cyrine 💼")  # Titre de la fenêtre
root.geometry("600x700")  # Dimensions de la fenêtre

# === Champs de saisie ===

# On crée un frame pour mieux gérer le layout
form_frame = tk.Frame(root)
form_frame.pack(pady=10)

# Label & Entry côte à côte (row=ligne, column=colonne)

tk.Label(form_frame, text="Nom complet").grid(row=0, column=0, sticky='w', padx=10, pady=5)
name_entry = tk.Entry(form_frame, width=40)
name_entry.grid(row=0, column=1, pady=5)

tk.Label(form_frame, text="Titre du poste").grid(row=1, column=0, sticky='w', padx=10, pady=5)
title_entry = tk.Entry(form_frame, width=40)
title_entry.grid(row=1, column=1, pady=5)

tk.Label(form_frame, text="Email").grid(row=2, column=0, sticky='w', padx=10, pady=5)
email_entry = tk.Entry(form_frame, width=40)
email_entry.grid(row=2, column=1, pady=5)

tk.Label(form_frame, text="Téléphone").grid(row=3, column=0, sticky='w', padx=10, pady=5)
phone_entry = tk.Entry(form_frame, width=40)
phone_entry.grid(row=3, column=1, pady=5)

tk.Label(form_frame, text="LinkedIn").grid(row=4, column=0, sticky='w', padx=10, pady=5)
linkedin_entry = tk.Entry(form_frame, width=40)
linkedin_entry.grid(row=4, column=1, pady=5)

tk.Label(form_frame, text="GitHub").grid(row=5, column=0, sticky='w', padx=10, pady=5)
github_entry = tk.Entry(form_frame, width=40)
github_entry.grid(row=5, column=1, pady=5)

tk.Label(form_frame, text="Résumé").grid(row=6, column=0, sticky='nw', padx=10, pady=5)
summary_text = tk.Text(form_frame, width=30, height=4)
summary_text.grid(row=6, column=1, pady=5)

tk.Label(form_frame, text="Compétences").grid(row=7, column=0, sticky='nw', padx=10, pady=5)
skills_text = tk.Text(form_frame, width=30, height=4)
skills_text.grid(row=7, column=1, pady=5)

tk.Label(form_frame, text="Formations").grid(row=8, column=0, sticky='nw', padx=10, pady=5)
education_text = tk.Text(form_frame, width=30, height=4)
education_text.grid(row=8, column=1, pady=5)

tk.Label(form_frame, text="Expériences").grid(row=9, column=0, sticky='nw', padx=10, pady=5)
experiences_text = tk.Text(form_frame, width=30, height=4)
experiences_text.grid(row=9, column=1, pady=5)

# === Variable pour stocker le chemin de la photo ===
photo_path = ""

# === Fonction pour choisir une photo ===
def select_photo():
    global photo_path
    filetypes = [("Images", "*.png *.jpg *.jpeg")]
    path = filedialog.askopenfilename(title="Choisir une photo", filetypes=filetypes)
    if path:
        photo_path = path
        messagebox.showinfo("Photo sélectionnée ✅", f"Photo ajoutée : {os.path.basename(path)}")

# Choix de la photo
tk.Button(root, text="📸 Choisir une photo", command=select_photo).pack(pady=5)

# Enregistrer
tk.Button(root, text="💾 Enregistrer et continuer", command=save_data).pack(pady=20)


# === Lancement de l'application ===
root.mainloop()
