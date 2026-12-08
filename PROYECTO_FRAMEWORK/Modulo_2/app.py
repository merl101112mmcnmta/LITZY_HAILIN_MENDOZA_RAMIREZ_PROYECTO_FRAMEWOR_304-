from flask import Flask
app = Flask(__name__)
@app.route("/")
def inicio():
    return '<a href="/suma">Suma</a>'
@app.route("/suma")
def acerca():         
    return "<h1>Este es el apartado de acerca</h1>"

@app.route("/nosotros")
def acerca():
    return "<h1>Este es el apartado de nosotros</h1>"