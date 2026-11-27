from flask import Flask, render_template, request, redirect, session
from data import faste_varer
import mysql.connector
app = Flask(__name__)

def get_conn():
    return mysql.connector.connect(
        host = "localhost",
        user = "seb",
        password = "$Sebastian@0982009!?$",
        database = "login"
    )

@app.route('/')
def index():
    return render_template("index.html")

@app.route('/arv')
def base():
    return render_template("base.html")

@app.route('/meny')
def  meny():
    return render_template("meny.html")

@app.route('/varer')
def varer():
    return render_template("varer.html", varer = faste_varer)


@app.route('/kontakt')
def kontakt():
    return render_template("kontakt.html")



@app.route('/register', methods = ["GET","POST"])
def register():
    if request.method == "POST":
        navn = request.form["navn"]
        passord = request.form["passord"]
        brukernavn = request.form["brukernavn"]
        adresse = request.form["adresse"]
        
        conn = get_conn() #oppretter databaseforbindelse
        cur = conn.cursor() # cursor-objekt som skal sende spørringer til databasen
        cur.execute(
            "INSERT INTO brukere (navn, brukernavn, passord, adresse) VALUES (%s, %s, %s, %s)", 
            (navn, brukernavn, passord, adresse)
        )
        conn.commit()
        cur.close()
        conn.close()
        return redirect("/login")

    return render_template('register.html')

@app.route("/login", methods=["GET", "POST"])
def login():
    feil = None
    if request.method == "POST":
        brukernavn = request.form["brukernavn"]
        passord = request.form["passord"]

        conn = get_conn()
        cur = conn.cursor()
        cur.execute(
            "SELECT navn FROM brukere WHERE brukernavn=%s AND passord=%s",
            (brukernavn, passord)
        )
        user = cur.fetchone()
        cur.close()
        conn.close()

        if user:
            session["navn"] = user[0]
            return redirect("/welcome")
        else:
            feil = "Feil brukernavn eller passord"

    return render_template("login.html", feil=feil)

@app.route("/welcome")
def welcome():
    navn = session.get("navn")
    if not navn:
        return redirect("/login")
    return render_template("welcome.html", name=navn)



if __name__ == "__main__":
    app.run()