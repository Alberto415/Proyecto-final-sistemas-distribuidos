from moviepy.editor import VideoFileClip, concatenate_videoclips
import os

def reensamblar(fragmentos_dir):
    clips = []
    for i in range(1, 11):
        # Buscar fragmento procesado por nodo1 o nodo2
        for sufijo in ["_nodo1.mp4", "_nodo2.mp4"]:
            path = os.path.join(fragmentos_dir, f"fragmento_{i}{sufijo}")
            if os.path.exists(path):
                clips.append(VideoFileClip(path))
                break
        else:
            print(f" Fragmento {i} faltante, se omitirá.")

    if not clips:
        print(" No hay fragmentos para ensamblar.")
        return

    final = concatenate_videoclips(clips)
    final.write_videofile("video_final.mp4", codec="libx264", audio_codec="aac")
    print("Video ensamblado como video_final.mp4")
