from segmentador import limpiar, segmentar_dp

# Mini red social utilizada solo como demostracion de aplicacion del segmentador.
PUBLICACIONES = [
    ("Hoy pintamos con acuarela", "#clasesdearteperu"),
    ("Feria del colegio", "#artedelima"),
    ("Ensayo de la obra", "#teatroenlima"),
    ("Una parte importante de mi dia", "#partedelavida"),
    ("Dia de playa con la familia", "#diadeplayaconfamilia"),
    ("Estudiando para el examen", "#examenprogramacion"),
]


def hashtag_a_palabras(hashtag):
    texto = limpiar(hashtag)
    _, palabras = segmentar_dp(texto)
    return palabras


if __name__ == "__main__":
    print("BUSCADOR DE PUBLICACIONES POR HASHTAG\n")
    print("Publicaciones guardadas:")

    for texto, h in PUBLICACIONES:
        print(f"  {h:<26} {texto}")

    consulta = input("\nBuscar la palabra (ENTER = arte): ").strip().lower() or "arte"

    print(f"\n--- Buscando '{consulta}' ---")

    # 1) Busqueda simple: el hashtag completo debe ser igual a la palabra.
    r1 = [h for _, h in PUBLICACIONES if h.lstrip("#").lower() == consulta]
    print(f"\n1) Sin segmentar (hashtag igual a la palabra): {len(r1)} resultados")
    print("  ", r1 or "ninguno")

    # 2) Busqueda por texto contenido, sin entender las palabras.
    r2 = [h for _, h in PUBLICACIONES if consulta in h.lower()]
    print(f"\n2) Buscando el texto dentro del hashtag: {len(r2)} resultados")
    for h in r2:
        print(f"   {h}")

    # 3) Con el segmentador DP se buscan palabras completas.
    print("\n3) Con el segmentador (palabras separadas por DP):")
    r3 = []

    for _, h in PUBLICACIONES:
        palabras = hashtag_a_palabras(h)
        if consulta in palabras:
            r3.append(h)
            print(f"   {h:<22} -> {' '.join(palabras)}")

    print(f"   {len(r3)} resultados")
