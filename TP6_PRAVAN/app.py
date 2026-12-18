# Ici on importe les outils de Flask : Flask, render_template et request (vu dans le slide 98, 113 et 132)
from flask import Flask, render_template, request
# Ici on importe le module json pour transformer une liste de dictionnaires en JSON (vu dans le slide 33)
import json

# Ici on instancie une application Flask (vu dans le slide 99)
app = Flask(__name__)

# Ici on declare la liste de dictionnaires persons (vu dans le slide 32)
persons = [
    # Ici on ajoute le premier dictionnaire avec les attributs nom, prenom, points (vu dans le slide 31)
    {"nom": "nom1", "prenom": "prenom1", "points": 5},
    # Ici on ajoute le deuxieme dictionnaire (vu dans le slide 31)
    {"nom": "nom2", "prenom": "prenom2", "points": 10},
    # Ici on ajoute le troisieme dictionnaire (vu dans le slide 31)
    {"nom": "nom3", "prenom": "prenom3", "points": 15}
# Ici on ferme la liste (vu dans le slide 32)
]


# Ici on definit une fonction qui compte le nombre de lignes du tableau (vu dans le slide 41)
def compterLignes():
    # Ici on initialise une variable a 0 (vu dans le slide 24)
    lignes = 0
    # Ici on utilise une boucle for pour parcourir la liste persons (vu dans le slide 38)
    for p in persons:
        # Ici on ajoute 1 a chaque personne (operateur arithmetique vu dans le slide 34)
        lignes = lignes + 1
    # Ici on retourne le resultat de la fonction (vu dans le slide 41)
    return lignes


# Ici on definit une fonction qui calcule le total des points (vu dans le slide 41)
def calculerPoints():
    # Ici on initialise une variable a 0 (vu dans le slide 24)
    total = 0
    # Ici on utilise une boucle for pour parcourir la liste persons (vu dans le slide 38)
    for p in persons:
        # Ici on additionne les points de chaque personne (dictionnaire vu dans le slide 31, operateur vu dans le slide 34)
        total = total + p["points"]
    # Ici on retourne le total (vu dans le slide 41)
    return total


# Ici on definit une fonction qui retourne la page index.html avec les donnees (vu dans le slide 41)
def afficherIndex():
    # Ici on retourne le document HTML avec les valeurs passees en parametre (vu dans le slide 126)
    return render_template("index.html", persons=persons, lignes=compterLignes(), points=calculerPoints())


# Ici on associe la route / a la fonction index (decorateur vu dans le slide 105)
@app.route("/")
# Ici on definit la fonction index (vu dans le slide 101)
def index():
    # Ici on retourne la page index.html (vu dans le slide 113)
    return afficherIndex()


# Ici on associe la route /formAdd a la fonction formAdd (vu dans le slide 105)
@app.route("/formAdd")
# Ici on definit la fonction formAdd (vu dans le slide 103)
def formAdd():
    # Ici on retourne le document formAdd.html (vu dans le slide 113)
    return render_template("formAdd.html")


# Ici on associe la route /addPerson a la fonction addPerson avec la methode POST (vu dans le slide 132)
@app.route("/addPerson", methods=["POST"])
# Ici on definit la fonction addPerson (vu dans le slide 132)
def addPerson():
    # Ici on recupere le champ nom du formulaire depuis l'objet form de request (vu dans le slide 132)
    nom = request.form["nom"]
    # Ici on recupere le champ prenom du formulaire (vu dans le slide 132)
    prenom = request.form["prenom"]
    # Ici on recupere le champ points et on le convertit en entier (vu dans le slide 132 et le slide 24)
    points = int(request.form["points"])
    # Ici on ajoute un nouveau dictionnaire a la fin de la liste (vu dans le slide 27)
    persons.append({"nom": nom, "prenom": prenom, "points": points})
    # Ici on retourne la page index.html mise a jour (vu dans le slide 126)
    return afficherIndex()


# Ici on associe la route /formDelete a la fonction formDelete (vu dans le slide 105)
@app.route("/formDelete")
# Ici on definit la fonction formDelete (vu dans le slide 103)
def formDelete():
    # Ici on retourne le document formDelete.html (vu dans le slide 113)
    return render_template("formDelete.html")


# Ici on associe la route /deletePerson a la fonction deletePerson avec la methode POST (vu dans le slide 132)
@app.route("/deletePerson", methods=["POST"])
# Ici on definit la fonction deletePerson (vu dans le slide 132)
def deletePerson():
    # Ici on recupere le numero saisi dans le champ id et on le convertit en entier (vu dans le slide 132 et le slide 24)
    numero = int(request.form["id"])
    # Ici on utilise une condition if avec des operateurs logiques pour verifier que le numero existe (vu dans le slide 35 et le slide 34)
    if numero >= 1 and numero <= compterLignes():
        # Ici on supprime l'element de la liste (les index commencent a 0) (vu dans le slide 27)
        persons.pop(numero - 1)
    # Ici on retourne la page index.html mise a jour (vu dans le slide 126)
    return afficherIndex()


# Ici on associe la route /dataJson a la fonction dataJson (vu dans le slide 105)
@app.route("/dataJson")
# Ici on definit la fonction dataJson (vu dans le slide 103)
def dataJson():
    # Ici on cree un dictionnaire qui contient les 3 variables persons, lignes et points (vu dans le slide 31)
    donnees = {"data": persons, "lignes": compterLignes(), "points": calculerPoints()}
    # Ici on transforme le dictionnaire en texte JSON (vu dans le slide 33)
    monJson = json.dumps(donnees)
    # Ici on affiche le JSON dans la console (vu dans le slide 15)
    print(monJson)
    # Ici on retourne dataJson.html en lui passant le JSON en parametre (vu dans le slide 126)
    return render_template("dataJson.html", monJson=monJson)


# Ici on verifie que le fichier est execute directement (vu dans le slide 56)
if __name__ == "__main__":
    # Ici on lance le serveur Flask sur le port 5000 (vu dans le slide 89 et le slide 91)
    app.run(debug=True)