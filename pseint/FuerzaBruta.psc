// Grupo 10 - Segmentador de hashtags y URLs sin espacios
// Pseudocodigo PSeInt - Version Fuerza Bruta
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

SubProceso FuerzaBruta(texto, n, inicio, costoActual, actual, cantidadActual, mejorCosto Por Referencia, mejorPalabras Por Referencia, mejorCantidad Por Referencia)
    Definir fin, costo, k Como Entero
    Definir trozo Como Cadena

    Si inicio > n Entonces
        Si costoActual < mejorCosto Entonces
            mejorCosto <- costoActual
            mejorCantidad <- cantidadActual

            Para k <- 1 Hasta cantidadActual Hacer
                mejorPalabras[k] <- actual[k]
            FinPara
        FinSi
    Sino
        Para fin <- inicio Hasta n Hacer
            trozo <- Subcadena(texto, inicio, fin)
            costo <- CostoPalabra(trozo)

            Si costo >= 0 Entonces
                actual[cantidadActual + 1] <- trozo

                FuerzaBruta(texto, n, fin + 1, costoActual + costo, actual, cantidadActual + 1, mejorCosto, mejorPalabras, mejorCantidad)
            FinSi
        FinPara
    FinSi
FinSubProceso

Proceso SegmentadorFuerzaBruta
    Definir texto Como Cadena
    Definir n, mejorCosto, mejorCantidad, i Como Entero
    Dimension actual[200]
    Dimension mejorPalabras[200]

    Escribir "Ingrese texto sin espacios ya limpio:"
    Leer texto

    n <- Longitud(texto) - 1
    mejorCosto <- 999999
    mejorCantidad <- 0

    FuerzaBruta(texto, n, 0, 0, actual, 0, mejorCosto, mejorPalabras, mejorCantidad)

    Si mejorCosto = 999999 Entonces
        Escribir "No se encontro una segmentacion valida."
    Sino
        Escribir "Costo minimo: ", mejorCosto
        Escribir "Segmentacion:"

        Para i <- 1 Hasta mejorCantidad Hacer
            Escribir Sin Saltar mejorPalabras[i]
            Si i < mejorCantidad Entonces
                Escribir Sin Saltar " | "
            FinSi
        FinPara
        Escribir ""
    FinSi
FinProceso
