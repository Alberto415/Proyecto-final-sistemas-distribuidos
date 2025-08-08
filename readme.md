# Mini Plataforma de Video Streaming P2P con Microservicios

## Objetivo General:
Construir un sistema distribuido que permita intercambiar fragmentos de video entre nodos de
forma P2P. Los fragmentos se distribuyen entre varios nodos, que pueden solicitarse
mutuamente los archivos faltantes.
Cada propuesta varía en arquitectura, tecnología y dificultad, pero todas comparten este
propósito.
##  Requerimientos mínimos (para todos los proyectos):

- Dividir un video en 10 fragmentos (archivos pequeños).
- Implementar nodos que intercambien fragmentos entre ellos (P2P).
- Microservicio o API que gestione qué fragmentos tiene cada nodo.
- Pub/Sub para notificar la disponibilidad de fragmentos a otros nodos.
- Interfaz básica (consola o logs) para pedir y recibir fragmentos.
- Usar contenedores (Docker), Swagger
- Entregar un reporte, nivel universitario con todo el proceso de contrucción y pruebas del
sistema
- Preparar un vídeo explicativo a modo de presentación para la entrega.

## Poryecto elegido: 2. Python (Individual) — DIFICULTAD: INTERMEDIA

### Tecnologías sugeridas:
- Flask (API REST)
- Sockets TCP simples
- Pub/Sub simulado internamente

### Arquitectura:

- 2 nodos simulados manualmente (pueden ser scripts separados o procesos).
- Comunicación por TCP o HTTP.
- Pub/Sub simulado con listas internas, sin Redis ni MQTT.
- El usuario decide manualmente a qué nodo conectarse.
- Logs claros.

## Estructura del Proyecto

```video-streaming-p2p/
PROYECTO_FINAL_SISTEMAS/
├── qodo/
├── cliente_server/
│   ├── cliente.py
│   └── server.py
├── contenedores/
│   └── docker-compose.yml
├── fragmentos/
├── fragmentos_recibidos/
├── fragmentos/
├── microservicio/
│   └── static/
│       └── video_final.mp4
├── templates/
│   ├── index.html
│   └── __init__.py
├── app.py
├── Dockerfile
├── nodos/
│   ├── __pycache__/
│   ├── __init__.py
│   ├── estado_nodos.py
│   ├── nodo1.py
│   └── nodo2.py
├── procesamiento_videos/
│   ├── __pycache__/
│   ├── __init__.py
│   ├── dividir.py
│   ├── leer_videos.py
│   └── unir_videos.py
├── static/
│   └── video_final.mp4
├── videos/
│   ├── perro.mp4
│   └── pruebasa.mp4
└── readme.md
```

### Componentes clave:

- Sistema cliente-servidor para comunicación
- Procesamiento distribuido con múltiples nodos
- Fragmentación y reconstrucción de videos
- Interfaz web para visualización
- Containerización con Docker

### Instrucciones de Uso:

Instalar las dependencias necesarias:

```bash
pip install cv2
```
Que es una interfaz fácil de usar para trabajar con funciones de procesamiento de imágenes y vídeo

```bash
pip install moviepy
```
Es una biblioteca (librería) de Python para la edición y manipulación de vídeo mediante programación, que permite realizar operaciones como cortar, concatenar, aplicar efectos, insertar títulos y superponer contenido.

## Ejecución
Para ejecutar el sistema primero tendremos nuestro video en la carpeta videos, el cual tiene el nombre de "perro" ya que asi se nombro para su creacion.

Posteriormenteya con nuestro video con su respecivo nombre, nos tendremos que ir a la carpeta "cliente_server" en donde se encuentran 2 archivos llamados "cliente" y "server", estos nos permiten interactuar con nuestro sistema, el cual nos permite dividir nuestro video en diferentes partes y luego unirlo nuevamente, para ello debemos seguir los siguientes pasos:

1. Abrir la terminal y ejecutar el siguiente comando para iniciar el servidor:

```
python server.py
```
Nuestro servidor estara escuchando, por tanto , podemos proceder a ejecutar el cliente:

2. Abrir otra terminal y ejecutar el siguiente comando para iniciar el cliente:

```
python cliente.py
```
Y empezara el proceso de fragmentación y reconstrucción de nuestro video. Para posteriormente preguntarte en que nodo quieres que se ejecute el proceso de fragmentación y reconstrucción de nuestro video.

Y nos desplegara en nuestras carpetas de "fragmentos", "recibidos"  y  "fragmentos_recibidos" todo el proceso de fragmentación y reconstrucción de nuestro video.

Esto nos dara paso a la siguiente parte del sistema, que es la visualización de nuestro video fragmentado y reconstruido.

Para ello debemos ejecutar el siguiente comando:

```
python app.py
```

Y nos desplegara una dirección web que es la que nos permitira visualizar nuestro video fragmentado y reconstruido.

```
http://127.0.0.1:5000/
```
En esta podremos ver nuestro resultado.

Junto con ello tambien tendremos acceso al estado de nuestros nodos, para poder visualizar en que nodo se trabajo y que fragmentos tiene.

```
http://127.0.0.1:5000/estado_nodos
```

Posteriormente se implemento flasgger crea una interfaz web en 
```bash
http://localhost:5000/apidocs/ 
```
donde puedes ver y probar los endpoints definidos con docstrings especiales (como el de /estado_nodos).
# PROCESO!!!
## Docker

Si prefieres utilizar Docker, puedes crear un contenedor utilizando docker-compose puedes crearlo ya que esta implementado:

Creamos nuestro contenedor
```
docker-compose build
```
Una vez que se termine de crear nuestro contener vamos a tener un mensaje parecido a ese:

```bash
[+] Building 5/5
 ✔ nodo1          Built                                                                                                                                                       
 ✔ nodo2          Built                                                                                                                                                       
 ✔ microservicio  Built                                                                                                                                                       
 ✔ servidor       Built                                                                         
 ✔ cliente        Built  
```

Una vez que se termine de crear nuestro contenedor podemos ejecutarlo con el siguiente comando:

```
docker-compose up
```

