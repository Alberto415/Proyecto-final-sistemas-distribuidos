from flask import Flask, jsonify  # se importa flask para crear el servidor web y jsonify para responder en formato json
import os  # se importa para manejar rutas de archivos

app = Flask(__name__)  # se crea la aplicacion flask

# se define la ruta donde se guardan los fragmentos procesados por los nodos
RUTA_FRAGMENTOS = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "fragmentos_recibidos"))

# endpoint que muestra el estado de los nodos
@app.route("/estado_nodos", methods=["GET"])
def estado_nodos():
    nodo1 = []  # lista para fragmentos procesados por nodo1
    nodo2 = []  # lista para fragmentos procesados por nodo2

    # se recorre la carpeta de fragmentos recibidos
    for archivo in os.listdir(RUTA_FRAGMENTOS):
        # se clasifica cada archivo segun el nodo que lo proceso
        if archivo.endswith("_nodo1.mp4"):
            nodo1.append(archivo)
        elif archivo.endswith("_nodo2.mp4"):
            nodo2.append(archivo)

    # se retorna la informacion en formato json
    return jsonify({
        "nodo1": nodo1,
        "nodo2": nodo2
    })

# se ejecuta la aplicacion si el archivo se corre directamente
if __name__ == "__main__":
    app.run(port=5000, debug=True)
