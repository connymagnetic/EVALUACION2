import requests
import urllib.parse

# URL base de la API de rutas de GraphHopper
route_url = "https://graphhopper.com/api/1/route?"
key = "22378653-3bd0-4365-8c66-dcee62a4bd49"  #  Reemplaza con tu clave válida


def geocodificar(ubicacion, key):
    """
    Función que obtiene las coordenadas (latitud y longitud)
    de una ubicación utilizando la API de Geocodificación de GraphHopper.
    """
    while ubicacion == "":
        ubicacion = input("Introduce tu ciudad actual: ")

    geocode_url = "https://graphhopper.com/api/1/geocode?"
    url = geocode_url + urllib.parse.urlencode({"q": ubicacion, "limit": "1", "key": key})

    respuesta = requests.get(url)
    datos_json = respuesta.json()
    estado = respuesta.status_code

    if estado == 200 and len(datos_json["hits"]) != 0:
        lat = datos_json["hits"][0]["point"]["lat"]
        lng = datos_json["hits"][0]["point"]["lng"]
        nombre = datos_json["hits"][0]["name"]
        valor = datos_json["hits"][0]["osm_value"]

        pais = datos_json["hits"][0].get("country", "")
        estado_local = datos_json["hits"][0].get("state", "")

        # Construir el nombre completo de la ubicación
        if estado_local and pais:
            nueva_ubicacion = f"{nombre}, {estado_local}, {pais}"
        elif pais:
            nueva_ubicacion = f"{nombre}, {pais}"
        else:
            nueva_ubicacion = nombre

        print(f"\n Geocodificación exitosa para {nueva_ubicacion} (Tipo: {valor})")
        print(f"URL usada: {url}")

    else:
        lat = "null"
        lng = "null"
        nueva_ubicacion = ubicacion
        if estado != 200:
            print(f" Error {estado} en geocodificación: {datos_json.get('message', 'Desconocido')}")

    return estado, lat, lng, nueva_ubicacion


def traducir_instruccion(instr):
    """
    Traduce las instrucciones básicas de GraphHopper al español.
    """
    traducciones = {
        "Continue": "Continúa",
        "Turn right": "Gira a la derecha",
        "Turn left": "Gira a la izquierda",
        "Head": "Dirígete",
        "Slight right": "Gira levemente a la derecha",
        "Slight left": "Gira levemente a la izquierda",
        "Keep right": "Mantente a la derecha",
        "Keep left": "Mantente a la izquierda",
        "Destination reached": "Has llegado a tu destino",
        "Roundabout": "En la rotonda",
        "Take the": "Toma la"
    }

    for eng, esp in traducciones.items():
        if instr.startswith(eng):
            return instr.replace(eng, esp)
    return instr


while True:
    print("\n+++++++++++++++++++++++++++++++++++++++++++++")
    print("Perfiles de vehículo disponibles en GraphHopper:")
    print("+++++++++++++++++++++++++++++++++++++++++++++")
    print("car, bike, foot")
    print("+++++++++++++++++++++++++++++++++++++++++++++")

    perfiles = ["car", "bike", "foot"]
    vehiculo = input("¿Qué medio de transporte estás utilizando?: ").lower()

    if vehiculo in ["quit", "q", "s", "salir"]:
        print(" Programa finalizado.")
        break
    elif vehiculo not in perfiles:
        print("No se ingresó un perfil válido. Se usará el perfil 'car'.")
        vehiculo = "car"

    # Ubicación de origen
    loc1 = input("Ubicación de inicio: ")
    if loc1 in ["quit", "q", "s", "salir"]:
        print(" Programa finalizado.")
        break
    origen = geocodificar(loc1, key)

    # Ubicación de destino
    loc2 = input("Destino: ")
    if loc2 in ["quit", "q", "s", "salir"]:
        print(" Programa finalizado.")
        break
    destino = geocodificar(loc2, key)

    print("=================================================")

    if origen[0] == 200 and destino[0] == 200:
        op = f"&point={origen[1]}%2C{origen[2]}"
        dp = f"&point={destino[1]}%2C{destino[2]}"
        ruta_url = route_url + urllib.parse.urlencode({"key": key, "vehicle": vehiculo}) + op + dp

        respuesta_ruta = requests.get(ruta_url)
        estado_ruta = respuesta_ruta.status_code
        datos_ruta = respuesta_ruta.json()

        print(f"Estado de la API de Rutas: {estado_ruta}")
        print(f"URL de la API de Rutas:\n{ruta_url}")
        print("=================================================")
        print(f" Direcciones desde {origen[3]} hasta {destino[3]} en {vehiculo}")
        print("=================================================")

        if estado_ruta == 200:
            distancia_km = datos_ruta["paths"][0]["distance"] / 1000
            distancia_millas = distancia_km / 1.61
            tiempo_ms = datos_ruta["paths"][0]["time"]
            horas = tiempo_ms / 1000 / 60 / 60

            print(f" Distancia total: {distancia_km:.2f} km / {distancia_millas:.2f} millas")
            print(f" Duración estimada: {horas:.2f} horas")
            print("=================================================")
            print(" Narrativa del viaje (en español):")
            print("-------------------------------------------------")

            for instruccion in datos_ruta["paths"][0]["instructions"]:
                texto = traducir_instruccion(instruccion["text"])
                distancia = instruccion["distance"] / 1000
                print(f"- {texto} ({distancia:.2f} km / {distancia / 1.61:.2f} millas)")

            print("=================================================")
        else:
            print(" Error en la ruta: " + datos_ruta.get("message", "Error desconocido."))
    else:
        print(" No se pudo calcular la ruta por  errores en la geocodificación.")
