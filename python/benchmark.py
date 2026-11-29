from time import perf_counter

from segmentador import limpiar, costo_palabra, segmentar_dp
from segmentadorFB import segmentar_fuerza_bruta


def fuerza_bruta_con_operaciones(texto, inicio=0, contador=None):
    if contador is None:
        contador = [0]

    n = len(texto)
    if inicio == n:
        return 0, [], contador[0]

    mejor_costo = float("inf")
    mejor_camino = None

    for fin in range(inicio + 1, n + 1):
        contador[0] += 1
        trozo = texto[inicio:fin]
        c = costo_palabra(trozo)

        if c is not None:
            costo_resto, camino_resto, _ = fuerza_bruta_con_operaciones(texto, fin, contador)

            if costo_resto != float("inf"):
                costo_total = c + costo_resto
                if costo_total < mejor_costo:
                    mejor_costo = costo_total
                    mejor_camino = [trozo] + camino_resto

    if mejor_camino is None:
        return float("inf"), [], contador[0]

    return mejor_costo, mejor_camino, contador[0]


def dp_con_operaciones(texto):
    n = len(texto)
    INF = float("inf")
    dp = [INF] * (n + 1)
    anterior = [-1] * (n + 1)
    dp[0] = 0
    operaciones = 0

    for i in range(1, n + 1):
        for j in range(i):
            operaciones += 1
            c = costo_palabra(texto[j:i])
            if c is not None and dp[j] + c < dp[i]:
                dp[i] = dp[j] + c
                anterior[i] = j

    palabras = []
    i = n
    while i > 0:
        j = anterior[i]
        palabras.append(texto[j:i])
        i = j

    return dp[n], palabras[::-1], operaciones


def tiempo_promedio(funcion, texto, repeticiones=20):
    inicio = perf_counter()
    for _ in range(repeticiones):
        funcion(texto)
    fin = perf_counter()
    return ((fin - inicio) / repeticiones) * 1000


def ejecutar_escenario(entrada):
    texto = limpiar(entrada)

    costo_fb, palabras_fb, operaciones_fb = fuerza_bruta_con_operaciones(texto)
    costo_dp, palabras_dp, operaciones_dp = dp_con_operaciones(texto)

    tiempo_fb = tiempo_promedio(segmentar_fuerza_bruta, texto)
    tiempo_dp = tiempo_promedio(segmentar_dp, texto)

    print("\nEntrada:", entrada)
    print("Texto limpio:", texto, "| n =", len(texto))
    print("Solucion FB:", " | ".join(palabras_fb), "| costo =", costo_fb)
    print("Solucion DP:", " | ".join(palabras_dp), "| costo =", costo_dp)
    print("Fuerza Bruta -> operaciones:", operaciones_fb, "| tiempo promedio:", f"{tiempo_fb:.3f} ms")
    print("Prog. Dinamica -> operaciones:", operaciones_dp, "| tiempo promedio:", f"{tiempo_dp:.3f} ms")


if __name__ == "__main__":
    print("COMPARACION FUERZA BRUTA VS PROGRAMACION DINAMICA")
    print("Los tiempos pueden variar segun el equipo y la ejecucion.")

    ejecutar_escenario("#clasesdearteperu")
    ejecutar_escenario("#diadeplayaconfamiliaenlima")
