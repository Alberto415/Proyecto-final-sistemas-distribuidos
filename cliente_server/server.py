import socket
import os
import sys

# agregar al path el directorio padre para importar modulos personalizados
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

# importar funciones de procesamiento desde los nodos
from nodos.nodo1 import procesar_fragmento as nodo1
from nodos.nodo2 import procesar_fragmento as nodo2

# configuracion del servidor
HOST = "localhost"
PORT = 5000

# definir carpeta donde se guardaran los fragmentos recibidos
fragmentos_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "fragmentos_recibidos"))
os.makedirs(fragmentos_dir, exist_ok=True)

# iniciar socket servidor tcp
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()
print("servidor esperando conexion...")

# aceptar conexion entrante
client, addr = server.accept()
print(f"conexion establecida desde {addr}")

fragmentos = []

# recibir nombre del nodo elegido por el cliente
nodo_elegido = client.recv(20).decode().strip()
print(f"a que nodo te quieres suscirbir: {nodo_elegido}")

# seleccionar funcion de procesamiento segun el nodo
nodos = {
    "nodo1": nodo1,
    "nodo2": nodo2
}
procesador = nodos.get(nodo_elegido)

# si el nodo no es valido, cerrar conexion
if not procesador:
    print("nodo invalido. cerrando conexion.")
    client.close()
    server.close()
    exit()

# recibir y procesar 10 fragmentos
for i in range(10):
    # leer encabezado: nombre (100 bytes) + tamaño (10 bytes)
    header = client.recv(110)
    file_name = header[:100].decode().strip()
    file_size = int(header[100:110].decode())

    print(f"recibiendo: {file_name} ({file_size} bytes)")
    path_destino = os.path.join(fragmentos_dir, file_name)

    # guardar fragmento recibido en disco
    with open(path_destino, "wb") as f:
        received = 0
        while received < file_size:
            data = client.recv(min(1024, file_size - received))
            f.write(data)
            received += len(data)

    # procesar fragmento con la funcion del nodo elegido
    procesado_path = procesador(path_destino)

    # guardar ruta del fragmento procesado
    fragmentos.append(procesado_path)

# reenviar fragmentos procesados al cliente
for path in fragmentos:
    file_name = os.path.basename(path)
    size = os.path.getsize(path)

    # construir encabezado fijo: nombre (100 bytes) + tamaño (10 bytes)
    name_fixed = file_name.ljust(100)
    size_fixed = str(size).zfill(10)
    header = (name_fixed + size_fixed).encode()
    client.send(header)

    # enviar contenido del archivo en bloques
    with open(path, "rb") as f:
        while True:
            data = f.read(1024)
            if not data:
                break
            client.send(data)

print("todos los fragmentos procesados reenviados al cliente.")



# rutas destino donde se copiara el video final
ruta_1 = r"C:\Users\gokuf\Videos\Nueva carpeta\proyecto_final_sistemas\static"
ruta_2 = r"C:\Users\gokuf\Videos\Nueva carpeta\proyecto_final_sistemas\microservicio\static"

# ruta del video final generado (se espera que ya exista en fragmentos_dir)
video_final_path = os.path.join(fragmentos_dir, "video_final.mp4")


if os.path.exists(video_final_path):
    try:
        import shutil  # se importa para copiar archivos
        shutil.copy(video_final_path, os.path.join(ruta_1, "video_final.mp4"))
        print(f"copiado a: {ruta_1}")
        shutil.copy(video_final_path, os.path.join(ruta_2, "video_final.mp4"))
        print(f"copiado a: {ruta_2}")
    except Exception as e:
        print(f"error al copiar el video final: {e}")
else:
    print("el archivo video_final.mp4 no existe, no se pudo copiar.")

# cerrar conexion
client.close()
server.close()
