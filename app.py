import mostrar_info as minf
import filtrar as fil
import os

def aplicacion(lista_1, lista_2, lista_3, lista_4, lista_5, lista_6, lista_7):
    """
    Creo un menu para que el usuario elija entre 22 posibles opciones (incluyendo salir)

    Args:
        7 listas con información.

    Return:
        Esta función no devuelve nada. Ejecuta funciones según lo necesite el usuario.
    """

    encendido = True
    matriz = []

    mensaje = f"""
            [1] Crear una matriz
            [2] Agregar personaje
            [3] Existencias
            [4] Existencias - Humanos
            [5] Existencias - No humanos
            [6] Mostrar matriz
            [7] Mostrar matriz de Saiyan
            [8] Mostrar más poderosos
            [9] Mostrar más inteligentes
           [10] Filtrar menor velocidad
           [11] Filtrar menor poder a Saiyan


            [22] Salir
                """

    mensaje_error = "Error! Inicializá primero la matriz 🚫🚫"

    while encendido:
        opcion = int(input("\n           Bienvenido👾! \n           Seleccioná una opcion: "))
        print(mensaje)
        matriz_filtrada = matriz #Matriz que cambia, mientras que "matriz" siempre vale lo mismo

        match opcion:
            case 1:
                matriz = minf.crear_matriz(lista_1, lista_2, lista_3, lista_4, lista_5, lista_6, lista_7)
                print("La matriz ha sido creada!🕶️")
            case 2:
                if len(matriz) != 0:
                    matriz = minf.agregar_personaje(matriz)
                    print("Matriz actualizada. Tu personaje ha sido agregado👍.")
                else:
                    print(mensaje_error)
            case 3:
                if len(matriz) != 0:
                    existencias = minf.obtener_existencias(matriz)
                    print(f"Hay {existencias} personajes en total")
                else:
                    print(mensaje_error)
            case 4:
                if len(matriz) != 0:
                    existencias = minf.existencia_humano(matriz)
                    print(f"Hay {existencias} personajes humanos..🙇‍♂️")
                else:
                    print(mensaje_error)
            case 5:
                if len(matriz) != 0:
                    existencias = minf.existencia_no_humano(matriz)
                    print(f"Hay {existencias} personajes NO humanos.. 👽??")
                else:
                    print(mensaje_error)
            case 6:
                if len(matriz) != 0:
                    minf.mostrar_detalle(matriz)
                else:
                    print(mensaje_error)
            case 7:
                if len(matriz) != 0:
                    minf.mostrar_Saiyan(matriz)
                else:
                    print(mensaje_error)
            case 8:
                if len(matriz) != 0:
                    minf.mostrar_con_parametros(matriz)
                else:
                    print(mensaje_error)
            case 9:
                if len(matriz) != 0:
                    minf.mostrar_con_parametros(matriz, parametro = "Inteligencia")
                else:
                    print(mensaje_error)
            case 10:
                if len(matriz) != 0:
                    matriz_filtrada = fil.filtrar_velocidad(matriz)
                    minf.mostrar_detalle(matriz_filtrada)
                else:
                    print(mensaje_error)
            case 11:
                if len(matriz) != 0:
                    matriz_filtrada = fil.filtrar_menor_poder(matriz)
                    minf.mostrar_detalle(matriz_filtrada)
                else:
                    print(mensaje_error)
            case 12:
                if len(matriz) != 0:
                    matriz_filtrada = fil.filtrar_nobinario_veloces(matriz)
                    minf.mostrar_detalle(matriz_filtrada)
                else:
                    print(mensaje_error)
            case 13:
                if len(matriz) != 0:
                    fil.devolver_promedios(matriz)
                else:
                    print(mensaje_error)
            case 22:
                print("Nos vemos!👋")
                encendido = False
                os.system('pause')
                os.system('cls')


