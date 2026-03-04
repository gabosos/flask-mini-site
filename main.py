from flask import Flask
import random
import string

app = Flask(__name__)

datos = [
    "Más del 50% de las personas entre 18 y 34 años se consideran dependientes de sus smartphones.",
    "Más del 60% de las personas responden mensajes de trabajo en los primeros 15 minutos después de salir.",
    "Muchas personas sienten estrés cuando no tienen acceso a internet o a su dispositivo.",
    "Las redes sociales están diseñadas para que pasemos el mayor tiempo posible en ellas.",
    "Una forma de combatir la dependencia tecnológica es practicar actividades que mejoren el estado de ánimo.",
    "Las redes sociales recopilan grandes cantidades de datos personales.",
    "La dependencia tecnológica es una de las áreas más estudiadas en la investigación moderna."
]

@app.route("/")
def home():
    return """
    <h1>Bienvenido</h1>
    <p>Haz clic abajo para ver un dato aleatorio sobre dependencia tecnológica.</p>
    <a href="/random_fact">¡Ver un dato aleatorio!</a>
    <br><br>
    <a href="/secret">pagina secreta</a>
    """

@app.route("/random_fact")
def random_fact():
    return f"""
    <h1>Dato sobre dependencia tecnológica</h1>
    <p>{random.choice(datos)}</p>
    <a href="/">Volver al inicio</a>
    """

@app.route("/secret")
def secret():
    caracteres = string.ascii_letters + string.digits + string.punctuation
    password = "".join(random.choice(caracteres) for i in range(12))

    return f"""
    <h1>Generador de Contraseñas</h1>
    <p>Tu contraseña segura es:</p>
    <h2>{password}</h2>
    <a href="/secret">Generar otra</a>
    <br><br>
    <a href="/">Volver al inicio</a>
    """

app.run(debug=True)