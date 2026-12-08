from flask import Flask
app = Flask(__name__)
@app.route("/")
def inicio():
    return """'<a href="/suma">Suma</a>'
    <br>
            <a href="/acerca">Resta</a>
    <br>
            <a href="/acerca">Multiplicacion</a>
    <br>
            <a href="/acerca">Divicion</a>
    """
@app.route("/suma")
def sumar():

    numero1 = 5
    numero2 = 3
    resultado = numero1 + numero2
    return f"""
    <h1>Suma de dos numeros con flask y jinja</h1>
    <br>
    <h1>{numero1} + {numero2} ={resultado}</h1>
    """
@app.route('/resta')
def Restar():
    return"Resta"

    numero1 = 5
    numero2 = 3
    resultado = numero1 - numero2
    return f"""
    <h1>La restar de dos numeros con flask y jinja</h1>
    <br>
    <h1>{numero1} - {numero2} ={resultado}</h1>
    """
@app.route("/Multiplicacion")
def Multiplicar():

    numero1 = 5
    numero2 = 4
    resultado = numero1 * numero2
    return f"""
    <h1>La multiplicacion de dos numeros con flask y jinja</h1>
    <br>
    <h|>{numero1} * {numero2} ={resultado}</h1>
    """
@app.route("/Divicion")
def Dividir():

    numero1 = 2
    numero2 = 4
    resultado = numero1 / numero2
    return f"""
    <h1>La divicion de dos numeros con flask y jinja</h1>
    <br>
    <h1>{numero1} / {numero2} ={resultado}</h1>
    """