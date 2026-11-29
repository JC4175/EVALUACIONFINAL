from segmentador import limpiar, costo_palabra


def segmentar_fuerza_bruta(texto, inicio=0):
    """Explora todas las segmentaciones posibles desde 'inicio' sin memoizacion."""
    n = len(texto)

    if inicio == n:
        return 0, []

    mejor_costo = float("inf")
    mejor_camino = None

    for fin in range(inicio + 1, n + 1):
        trozo = texto[inicio:fin]
        c = costo_palabra(trozo)

        if c is not None:
            costo_resto, camino_resto = segmentar_fuerza_bruta(texto, fin)

            if costo_resto != float("inf"):
                costo_total = c + costo_resto

                if costo_total < mejor_costo:
                    mejor_costo = costo_total
                    mejor_camino = [trozo] + camino_resto

    if mejor_camino is None:
        return float("inf"), []

    return mejor_costo, mejor_camino


if __name__ == "__main__":
    print("Segmentador por fuerza bruta (escribe 'salir' para terminar)")

    while True:
        entrada = input("\nHashtag o URL: ")
        if entrada.strip().lower() == "salir":
            break

        texto = limpiar(entrada)
        if texto == "":
            print("No escribiste nada valido.")
            continue

        costo, palabras = segmentar_fuerza_bruta(texto)
        print("Texto limpio :", texto)
        print("Segmentado   :", " ".join(palabras))
        print("Costo total  :", costo)
