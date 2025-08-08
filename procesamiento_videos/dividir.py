from moviepy.editor import VideoFileClip  # clase para cargar y manipular archivos de video
import os  # para manejar rutas y verificar existencia de archivos
from time import sleep  # para pausar entre la escritura de fragmentos

# funcion principal para dividir un video en 10 partes iguales
def dividir(archivo_video=None):
    # si no se especifica ruta, se usa un video por defecto
    if archivo_video is None:
        full_video = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "videos", "perro.mp4"))
    else:
        full_video = os.path.abspath(archivo_video)

    # verificar que el archivo exista
    if not os.path.exists(full_video):
        print(f"error: el archivo {full_video} no existe")
        return False

    numero_fragmentos = 10  # cantidad de partes en que se dividira el video
    output_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "fragmentos"))  # carpeta de salida
    os.makedirs(output_dir, exist_ok=True)  # crear carpeta si no existe

    # evitar reprocesar si los fragmentos ya existen
    if all(os.path.exists(os.path.join(output_dir, f"fragmento_{i + 1}.mp4")) for i in range(numero_fragmentos)):
        print("los fragmentos ya existen")
        return True

    try:
        video = VideoFileClip(full_video)  # cargar el video completo
        duracion_total = video.duration  # obtener duracion en segundos
        duracion_cada_parte = duracion_total / numero_fragmentos  # calcular duracion por fragmento

        # recorrer cada fragmento y guardarlo como archivo independiente
        for i in range(numero_fragmentos):
            tiempo_inicio = i * duracion_cada_parte
            tiempo_fin = (i + 1) * duracion_cada_parte
            parte = video.subclip(tiempo_inicio, tiempo_fin)  # extraer subclip
            nombre = os.path.join(output_dir, f"fragmento_{i + 1}.mp4")  # definir nombre de salida
            parte.write_videofile(nombre)  # guardar fragmento en disco
            print(f"listo: {nombre}")
            sleep(1)  # pausa de 1 segundo para evitar saturacion

        video.close()  # liberar recurso
        print("video dividido en 10 partes exitosamente")
        return True

    except Exception as e:
        print(f"error al dividir el video: {e}")
        return False

# ejecutar la funcion si el archivo se corre directamente
if __name__ == "__main__":
    dividir()
