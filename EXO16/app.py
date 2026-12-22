from flask import Flask, redirect, render_template, request, url_for,jsonify #Importe Flask rendu html et http
from flaskext.mysql import MySQL # importer l'extention flask-mysql

app = Flask(__name__) # crée l'application Flask



mysql = MySQL()   # Initialize the MySQL extension object
app.config['MYSQL_DATABASE_HOST'] = 'localhost' #setting server name 
app.config['MYSQL_DATABASE_USER'] = 'root' # username
app.config['MYSQL_DATABASE_PASSWORD'] = 'pass_root'        #password
app.config['MYSQL_DATABASE_DB'] = 'db_persons' #target database name 


mysql.init_app(app) #binding MySQL to the flask app


@app.route("/", methods=["GET"])
def index():
    conn = mysql.connect() #connect la bdd
    cursor = conn.cursor() #crée un curseur

    cursor.execute("SELECT id,nom,prenom,points FROM person") #lecture de la table
    data = cursor.fetchall() #toutes les llignes

    cursor.close() #ferme le curseur
    conn.close() #ferme la cnx mysql

    nb_lignes=len(data)
    total_points=sum(row[3] for row in data if row[3] is not None)

    return render_template("index.html",data=data,nb_lignes=nb_lignes,total_points=total_points) #rend le tableau, le nombres des lignes, et le somme des points 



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




@app.route ("/formUpdate", methods= ["GET"])
def form_update():
    return render_template("formUpdate.html") #affiche formulaire mise a jour


@app.route("/updatePerson",methods = ["POST"]) #Route post pour faire une mise a jour du formulaire
def doUpdatePerson(): # controleur de /doupdateperson
    id = request.form.get("valId") # recupere la valeur du champ valID
    nom = request.form.get("valNom") # Récupère la valeur du champ valNom
    prenom = request.form.get("valPrenom") # Récupère la valeur du champ valprenom
    points = request.form.get("valPoints") # Récupère la valeur du champ valpoints


    conn = mysql.connect() #connect la bdd
    cursor = conn.cursor() #crée un curseur

    cursor.execute(
        "UPDATE person SET nom =%s, prenom = %s, points = %s WHERE id = %s", #mise a joure de la personne par son ID
        (nom, prenom, points, id),
    )

    conn.commit() #confirme la requete

    cursor.close() #ferme le curseur
    conn.close() #ferme la cnx mysql

    return redirect("/formUpdate")


@app.route("/formDelete", methods=["GET"])
def form_delete():
    return render_template("formDelete.html") # Affiche le formulaire de suppression

@app.route("/deletePerson", methods=["POST"])
def deletePerson():
    id = request.form.get("valId") # recupere la valeur du champ valID

    conn = mysql.connect() #connect la bdd
    cursor = conn.cursor() #crée un curseur

    cursor.execute(
        "DELETE FROM person WHERE id =%s",
        (id,), # Supprime la ligne correspondant à l'IDs

    )

    conn.commit() #confirme la requete

    cursor.close() #ferme le curseur
    conn.close() #ferme la cnx mysql   


    return redirect(url_for("form_delete"))


@app.route("/datejson", methods=["GET"])
def date_json():
    conn = mysql.connect() #connect la bdd
    cursor = conn.cursor() #crée un curseur

    cursor.execute("SELECT id,nom,prenom,points FROM person") # Read rows
    rows = cursor.fetchall()

    cursor.close() #ferme le curseur
    conn.close() #ferme la cnx mysql   

    result = [ #thr format of rows
        {"id":r[0],"nom":r[1],"prenom":r[2],"points":r[3]}
        for r in rows
    ]

    return jsonify(result)



if __name__ == "__main__":
    app.run(host="0.0.0.0",port=5000, debug=True)