# Necesitamos instalar la libreria requests
# pip install requests
import json
import requests

# URL de la API de Voicebox
url = "http://127.0.0.1:17493/"

# Funcion para obtener los discursos de la API de Voicebox
def get_speeches():
    speeches = []
    offset = 0

    while True:
        # Hacemos la solicitud a la API de Voicebox con el offset
        response = requests.get(
            url + "history",
            params={"offset": offset, "limit": 50},
            timeout=30)
        # Verificamos si la solicitud fue exitosa
        if response.status_code == 200:
            data = response.json()
            elements = data.get("items")
            speeches.extend(elements)

            #Si hay menos de 50 discursos, significa que hemos llegado al final de la lista
            if len(data["items"]) < 50:
                break
            offset += 50

        else:
            print("Error al obtener los discursos")
            break
    if response.status_code == 200:
        return speeches
    else:
        print("Error al obtener los discursos")
        return []

if __name__ == "__main__":
    try:
        speeches = get_speeches()
        print(f"Total de registros: {len(speeches)}")
        print(json.dumps(speeches, ensure_ascii=False, indent=2))
    except requests.RequestException as error:
        print(f"No se pudo consultar Voicebox: {error}")