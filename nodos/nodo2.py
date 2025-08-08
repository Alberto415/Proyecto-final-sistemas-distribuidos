import shutil

def procesar_fragmento(path):
    nuevo_path = path.replace(".mp4", "_nodo2.mp4")
    shutil.copy(path, nuevo_path)
    return nuevo_path
