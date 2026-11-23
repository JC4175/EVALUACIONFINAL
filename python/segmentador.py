import re

# Diccionario compartido por los algoritmos del proyecto.
# El costo representa la preferencia de usar cada palabra en la segmentacion.
COSTOS = {
    "clases": 1, "clase": 1, "de": 1, "del": 1, "la": 1, "el": 1, "los": 1, "las": 1,
    "un": 1, "una": 1, "y": 2, "en": 1, "con": 1, "por": 1, "para": 1, "que": 1,
    "arte": 1, "peru": 1, "lima": 1, "musica": 1, "dibujo": 1, "teatro": 1,
    "mi": 1, "mis": 1, "colegio": 1, "profe": 1, "profesor": 1, "profesora": 1,
    "hola": 1, "buenos": 1, "buenas": 1, "dias": 1, "tardes": 1, "noches": 1,
    "feliz": 1, "dia": 1, "vida": 1, "amor": 1, "amo": 1, "amigos": 1, "familia": 1,
    "viaje": 1, "viajes": 1, "comida": 1, "fiesta": 1, "playa": 1, "sol": 1,
    "futbol": 1, "perro": 1, "gato": 1, "estudio": 1, "programacion": 1,
    "dinamica": 1, "universidad": 1, "tarea": 1, "examen": 1, "nota": 1,
    "parte": 1, "partes": 1, "feria": 1, "concurso": 1,
    "curso": 1, "cursos": 1, "zapatillas": 1, "correr": 1, "hombre": 1, "nike": 1,
}

PENALIZACION = 10  # costo de una letra suelta que no esta en el diccionario


def limpiar(entrada):
    """Prepara un hashtag o URL y devuelve la cadena que se segmentara.

    Hashtag:
        #clasesdearteperu -> clasesdearteperu

    URL con ruta:
        https://www.tienda.com/cursosdeprogramacion -> cursosdeprogramacion

    Dominio sin ruta:
        www.universidad.com -> universidad
    """
    t = entrada.strip().lower()
    t = re.sub(r"^https?://", "", t)
    t = re.sub(r"^www\.", "", t)
    t = t.lstrip("#")

    # Si es una URL con ruta, se segmenta la ruta y no el dominio.
    if "/" in t:
        dominio, ruta = t.split("/", 1)
        t = ruta if ruta else dominio

    # Ignora parametros y fragmentos de la URL.
    t = t.split("?", 1)[0]
    t = t.split("#", 1)[0]

    # Para dominios sin ruta elimina la extension conocida.
    t = re.sub(r"\.(com|pe|org|net|edu)$", "", t)

    return re.sub(r"[^a-z0-9]", "", t)


def costo_palabra(palabra):
    """Devuelve el costo de usar una palabra; None si el tramo no es valido."""
    if palabra in COSTOS:
        return COSTOS[palabra]
    if palabra.isdigit():
        return 1
    if len(palabra) == 1:
        return PENALIZACION
    return None


def segmentar_dp(texto):
    """Programacion dinamica bottom-up con reconstruccion de la solucion."""
    n = len(texto)
    INF = float("inf")
    dp = [INF] * (n + 1)
    anterior = [-1] * (n + 1)
    dp[0] = 0

    for i in range(1, n + 1):
        for j in range(i):
            c = costo_palabra(texto[j:i])
            if c is not None and dp[j] + c < dp[i]:
                dp[i] = dp[j] + c
                anterior[i] = j

    if dp[n] == INF:
        return INF, []

    palabras = []
    i = n
    while i > 0:
        j = anterior[i]
        palabras.append(texto[j:i])
        i = j

    return dp[n], palabras[::-1]


if __name__ == "__main__":
    print("Segmentador de hashtags y URLs (escribe 'salir' para terminar)")

    while True:
        entrada = input("\nHashtag o URL: ")
        if entrada.strip().lower() == "salir":
            break

        texto = limpiar(entrada)
        if texto == "":
            print("No escribiste nada valido.")
            continue

        costo, palabras = segmentar_dp(texto)
        print("Texto limpio :", texto)
        print("Segmentado   :", " ".join(palabras))
        print("Costo total  :", costo)
