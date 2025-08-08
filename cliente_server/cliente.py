import sys
import os
import socket
import shutil
from moviepy.editor import VideoFileClip, concatenate_videoclips

# Agregar el directorio raíz al path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

# Importar la función dividir correctamente
from procesamiento_videos.dividir import dividir



HOST = "localhost"
PORT = 5000



# Dividir el video
if not dividir():
    exit()

# Crear socket cliente
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

# Elegir nodo
nodo_elegido = input("Elige el nodo para procesar (nodo1 / nodo2): ").strip()
nodo_elegido_fixed = nodo_elegido.ljust(20).encode()
client.send(nodo_elegido_fixed)


# Carpeta donde están los fragmentos originales
fragmentos_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "fragmentos"))

# Enviar fragmentos al servidor
for i in range(1, 11):
    fragmento = os.path.join(fragmentos_dir, f"fragmento_{i}.mp4")
    if not os.path.exists(fragmento):
        print(f"Fragmento faltante: {fragmento}")
        continue

    size = os.path.getsize(fragmento)
    name_fixed = f"fragmento_{i}.mp4".ljust(100)
    size_fixed = str(size).zfill(10)
    header = (name_fixed + size_fixed).encode()
    client.send(header)

    with open(fragmento, "rb") as f:
        while True:
            data = f.read(1024)
            if not data:
                break
            client.send(data)

# Carpeta donde se guardarán los fragmentos procesados
recibidos_dir = os.path.join(fragmentos_dir, "recibidos")
os.makedirs(recibidos_dir, exist_ok=True)

# Recibir fragmentos procesados del servidor
for i in range(1, 11):
    header = client.recv(110)
    frag_name = header[:100].decode().strip()
    frag_size = int(header[100:110].decode())

    print(f"Recibiendo: {frag_name} ({frag_size} bytes)")
    path_destino = os.path.join(recibidos_dir, frag_name)
    with open(path_destino, "wb") as f:
        received = 0
        while received < frag_size:
            data = client.recv(min(1024, frag_size - received))
            f.write(data)
            received += len(data)

print("Todos los fragmentos reenviados recibidos.")
client.close()

# Reensamblar el video
print("Reensamblando video...")
clips = []
for i in range(1, 11):
    path_nodo1 = os.path.join(recibidos_dir, f"fragmento_{i}_nodo1.mp4")
    path_nodo2 = os.path.join(recibidos_dir, f"fragmento_{i}_nodo2.mp4")

    if os.path.exists(path_nodo1):
        clips.append(VideoFileClip(path_nodo1))
    elif os.path.exists(path_nodo2):
        clips.append(VideoFileClip(path_nodo2))
    else:
        print(f"Falta el fragmento {i}, no se puede reensamblar.")
        exit()

final = concatenate_videoclips(clips)
final_path = os.path.join(fragmentos_dir, "video_final.mp4")
final.write_videofile(final_path, codec="libx264", audio_codec="aac")
print(f"Video final generado: {final_path}")

# Rutas de destino
ruta_1 = r"C:\Users\gokuf\Videos\proyecto_final_sistemas\static"
ruta_2 = r"C:\Users\gokuf\Videos\proyecto_final_sistemas\microservicio\static"

# Copiar el video final a ambas rutas
try:
    shutil.copy(final_path, os.path.join(ruta_1, "video_final.mp4"))
    print(f" Copiado a: {ruta_1}")
    shutil.copy(final_path, os.path.join(ruta_2, "video_final.mp4"))
    print(f" Copiado a: {ruta_2}")
except Exception as e:
    print(f" Error al copiar el video final: {e}")

    video_final_origen = os.path.join(os.path.dirname(__file__), "..", "video_final.mp4")

# ruta origen del video final
video_final_origen = r"C:\Users\gokuf\Videos\Nueva carpeta\proyecto_final_sistemas\fragmentos\video_final.mp4"

# rutas destino
ruta_1 = r"C:\Users\gokuf\Videos\Nueva carpeta\proyecto_final_sistemas\static"
ruta_2 = r"C:\Users\gokuf\Videos\Nueva carpeta\proyecto_final_sistemas\microservicio\static"

# asegurar que las carpetas destino existen
os.makedirs(ruta_1, exist_ok=True)
os.makedirs(ruta_2, exist_ok=True)

# copiar el archivo directamente
try:
    shutil.copy(video_final_origen, os.path.join(ruta_1, "video_final.mp4"))
    print(f"copiado a: {ruta_1}")
    shutil.copy(video_final_origen, os.path.join(ruta_2, "video_final.mp4"))
    print(f"copiado a: {ruta_2}")
except Exception as e:
    print(f"error al copiar el video final: {e}")