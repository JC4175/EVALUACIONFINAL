// Grupo 10 - Segmentador de hashtags y URLs sin espacios
// Pseudocodigo PSeInt - Version Programacion Dinamica Bottom-Up
// El texto recibido por el algoritmo ya debe estar limpio, sin # ni dominio.

Funcion costo <- CostoPalabra(palabra)
    Definir costo Como Entero

    Si palabra = "clases" O palabra = "clase" O palabra = "de" O palabra = "del" O palabra = "la" O palabra = "el" O palabra = "los" O palabra = "las" O palabra = "un" O palabra = "una" O palabra = "en" O palabra = "con" O palabra = "por" O palabra = "para" O palabra = "que" O palabra = "arte" O palabra = "peru" O palabra = "lima" O palabra = "musica" O palabra = "dibujo" O palabra = "teatro" O palabra = "parte" O palabra = "vida" O palabra = "dia" O palabra = "playa" O palabra = "familia" O palabra = "examen" O palabra = "programacion" O palabra = "curso" O palabra = "cursos" Entonces
        costo <- 1
    Sino
        Si palabra = "y" Entonces
            costo <- 2
        Sino
            Si Longitud(palabra) = 1 Entonces
                costo <- 10
            Sino
                costo <- -1
            FinSi
        FinSi
    FinSi
FinFuncion

Proceso SegmentadorDP
    Definir texto, trozo Como Cadena
    Definir n, i, j, costo, pos, INF Como Entero

    Escribir "Ingrese texto sin espacios ya limpio:"
    Leer texto

    n <- Longitud(texto)
    INF <- 999999

    Dimension dp[201]
    Dimension anterior[201]
    Dimension resultado[201]

    dp[1] <- 0
    anterior[1] <- -1

    Para i <- 2 Hasta n + 1 Hacer
        dp[i] <- INF
        anterior[i] <- -1
    FinPara

    Para i <- 1 Hasta n Hacer
        Para j <- 0 Hasta i - 1 Hacer
            trozo <- Subcadena(texto, j, i - 1)
            costo <- CostoPalabra(trozo)

            Si costo >= 0 Entonces
                Si dp[j + 1] + costo < dp[i + 1] Entonces
                    dp[i + 1] <- dp[j + 1] + costo
                    anterior[i + 1] <- j
                FinSi
            FinSi
        FinPara
    FinPara

    Si dp[n + 1] = INF Entonces
        Escribir "No se encontro una segmentacion valida."
    Sino
        Escribir "Costo minimo: ", dp[n + 1]
        Escribir "Reconstruccion de derecha a izquierda:"

        pos <- n
        Mientras pos > 0 Hacer
            j <- anterior[pos + 1]
            trozo <- Subcadena(texto, j, pos - 1)
            Escribir trozo
            pos <- j
        FinMientras
    FinSi
FinProceso
