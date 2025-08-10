import json
from jinja2 import Environment, FileSystemLoader
import os

# Charger les données JSON
with open("data/cv_data.json", "r", encoding="utf-8") as f:
    data = json.load(f)

# Préparer le moteur Jinja2
env = Environment(loader=FileSystemLoader('templates'))
template = env.get_template("cv_template.html")

# Rendu HTML avec les données du CV
output_from_template = template.render(data)

# Créer le dossier output s'il n'existe pas
os.makedirs("output", exist_ok=True)

# Écrire le fichier HTML
with open("output/cv.html", "w", encoding="utf-8") as f:
    f.write(output_from_template)

print("✅ CV HTML généré avec succès dans output/cv.html !")
