from flask import Flask, render_template, jsonify
from flasgger import Swagger
import os

app = Flask(__name__)
swagger = Swagger(app)

VIDEO = 'video_final.mp4'

@app.route('/')
def index():
    ruta = os.path.join('static', VIDEO)
    if os.path.exists(ruta):
        return render_template('index.html', video=VIDEO)
    else:
        return render_template('index.html', video=None)

@app.route('/estado_nodos', methods=['GET'])
def estado_nodos():
    """
    Consulta el estado de los fragmentos procesados por cada nodo.
    ---
    responses:
      200:
        description: Fragmentos por nodo
        schema:
          type: object
          properties:
            nodo1:
              type: array
              items:
                type: string
            nodo2:
              type: array
              items:
                type: string
    """
    ruta_fragmentos = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "fragmentos_recibidos"))
    nodo1 = []
    nodo2 = []

    if os.path.exists(ruta_fragmentos):
        for archivo in os.listdir(ruta_fragmentos):
            if "nodo1" in archivo:
                nodo1.append(archivo)
            elif "nodo2" in archivo:
                nodo2.append(archivo)

    return jsonify({
        "nodo1": nodo1,
        "nodo2": nodo2
    })

if __name__ == '__main__':
    app.run(debug=True)
