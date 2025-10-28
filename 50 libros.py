from flask import Flask, jsonify, request

import random

import string



app = Flask(__name__)



# Función para generar nombres de autores aleatorios

def generar_autor():

  nombres = ["Carlos", "María", "Juan", "Ana", "Luis", "Elena", "Pedro", "Laura", 

        "Miguel", "Sofia", "David", "Isabel", "Javier", "Carmen", "Daniel", "Rosa"]

  apellidos = ["García", "Rodríguez", "González", "Fernández", "López", "Martínez", "Sánchez"]

   

  return f"{random.choice(nombres)} {random.choice(apellidos)}"



def generar_titulo():

  prefijos = ["El misterio de", "La historia de", "Crónicas de", "El secreto de"]

  sustantivos = ["tiempo", "corazón", "destino", "olvido", "amanecer"]

  return f"{random.choice(prefijos)} {random.choice(sustantivos)}"



def generar_isbn():

  prefijo = "978"

  grupo = ''.join(random.choices(string.digits, k=3))

  editorial = ''.join(random.choices(string.digits, k=2))

  titulo = ''.join(random.choices(string.digits, k=4))

  digito_control = random.choice(string.digits)

  return f"{prefijo}-{grupo}-{editorial}-{titulo}-{digito_control}"



# Endpoint para generar libros

@app.route('/api/libros', methods=['GET'])

def generar_libros():

  try:

    cantidad = request.args.get('cantidad', default=50, type=int)

     

    if cantidad <= 0 or cantidad > 1000:

      return jsonify({"error": "La cantidad debe estar entre 1 y 1000"}), 400

     

    biblioteca = []

    for i in range(cantidad):

      libro = {

        "id": i + 1,

        "autor": generar_autor(),

        "titulo": generar_titulo(),

        "isbn": generar_isbn(),

        "año": random.randint(1950, 2024)

      }

      biblioteca.append(libro)

     

    return jsonify({

      "total_libros": len(biblioteca),

      "libros": biblioteca

    })

   

  except Exception as e:

    return jsonify({"error": str(e)}), 500



# Endpoint para un solo libro

@app.route('/api/libro', methods=['GET'])

def generar_libro():

  libro = {

    "autor": generar_autor(),

    "titulo": generar_titulo(),

    "isbn": generar_isbn(),

    "año": random.randint(1950, 2024)

  }

  return jsonify(libro)



# Endpoint de salud

@app.route('/api/health', methods=['GET'])

def health_check():

  return jsonify({"status": "OK", "message": "API de Biblioteca funcionando"})



if __name__ == '__main__':

  app.run(debug=True, port=5000)
