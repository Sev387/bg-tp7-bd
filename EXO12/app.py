from flask import Flask, redirect, render_template, request, url_for #Importe Flask rendu html et http
from flaskext.mysql import MySQL # importer l'extention flask-mysql

app = Flask(__name__) # crée l'application Flask



mysql = MySQL()   # Initialize the MySQL extension object
app.config['MYSQL_DATABASE_HOST'] = 'localhost' #setting server name 
app.config['MYSQL_DATABASE_USER'] = 'root' # username
app.config['MYSQL_DATABASE_PASSWORD'] = 'pass_root'        #password
app.config['MYSQL_DATABASE_DB'] = 'db_persons' #target database name 


mysql.init_app(app) #binding MySQL to the flask app


@app.route("/", methods=["GET"])
def home():
    return redirect(url_for("form_add"))

@app.route("/formAdd", methods = ["GET"]) #Route get affiche le formulaire
def form_add(): # controleur de /formadd
    return render_template("formAdd.html") #template html depuis templates



@app.route("/addPerson",methods = ["POST"]) #Route post recevant les données le formulaire
def add_person(): # controleur de /addPerson
    nom = request.form.get("valNom") # Récupère la valeur du champ valNom
    prenom = request.form.get("valPrenom") # Récupère la valeur du champ valprenom
    points = request.form.get("valPoints") # Récupère la valeur du champ valpoints


    conn = mysql.connect() #connect la bdd
    cursor = conn.cursor() #crée un curseur

    cursor.execute("SELECT MAX(id) FROM person") #recupere le max id dans la table person
    row = cursor.fetchone() #la premiere ligne de resultat
    max_ID = row[0] if row and row[0] is not None else 0  # si la table est vide
    new_ID = max_ID + 1 # incrementation du dernier id

    cursor.execute ( #requete SQL
        "INSERT INTO Person (id,nom,prenom,points) VALUES (%s,%s,%s,%s)",
        (new_ID, nom, prenom, points), # tuples a inserer
    )

    conn.commit() #confirme la requete

    cursor.close() #ferme le curseur
    conn.close() #ferme la cnx mysql

    return redirect(url_for("form_add"))

if __name__ == "__main__":
    app.run(host="0.0.0.0",port=5000, debug=True)