# Librerias a cargar
import json
import requests

# URL de Voicebox
url = "http://127.0.0.1:17493/"

# peticion a Voicebox

try:
    response = requests.get(url + "history")
    if response.status_code == 200:
        print("Conexión exitosa a Voicebox.")
        data = response.json()
        elements = data.get("items")
        print(elements)
    else:
        print("Error: No se pudo conectar a Voicebox. Asegúrate de que el servicio esté en ejecución.")
        exit()
except requests.exceptions.ConnectionError:
    print("Error: No se pudo conectar a Voicebox. Asegúrate de que el servicio esté en ejecución.")
    exit()
