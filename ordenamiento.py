import filtrar as fil
from miscellaneous import encontrar_indices



# Armo un selection_order general (o intento)

def buscar_indice_mayor(matriz: list[list], indice_columna: int, indice_inicio: int, tipo: str = "DES"):
    """
    Busca el índice de la fila con el mayor o menor valor en la columna numérica, según 
    el tipo que le pase por parámetro.

    Args:
        La matriz original
        el indice de la columna y fila que se estaban iterando
        el mismo tipo de la otra funcion -> TMb seteado a DES
    
    Return:
        El "mejor" indice, segun el tipo de ordenamiento.
    """
    indice_mejor = indice_inicio

    for i in range(indice_inicio + 1, len(matriz[indice_columna])):
        valor_actual = int(matriz[indice_columna][i])
        valor_mejor = int(matriz[indice_columna][indice_mejor])

        if tipo == "DES" and valor_actual > valor_mejor:
            indice_mejor = i
        elif tipo == "ASC" and valor_actual < valor_mejor:
            indice_mejor = i

    return indice_mejor



def ordenar_matriz(matriz: list[list], tipo: str = "DES", parametro : str = "Inteligencia"):
    """
    Dada una matriz, la función itera sobre la fila que le pasamos por parámetro
    y la ordena segun el tipo.

    Args: 
        matriz original
        tipo, ya sea ASC o DES -> seteado a DES
        parametro para ver qué lista iteramos
    
    Return:
        la matriz ordenada.
    """

    indice_columna = encontrar_indices(parametro)
    cantidad = len(matriz[indice_columna])

    for indice_actual in range(cantidad - 1):
        indice_mejor = buscar_indice_mayor(matriz, indice_columna, indice_actual, tipo)

        if indice_mejor != indice_actual:
           
            for col in range(len(matriz)):
                auxiliar = matriz[col][indice_actual]
                matriz[col][indice_actual] = matriz[col][indice_mejor]
                matriz[col][indice_mejor] = auxiliar

    return matriz



# [17] y [16] Ordenar no humanos

def ordenar_no_humanos (matriz: list[list], 
                                     tipo:str = "DES", 
                                     parametro:str = "Inteligencia") -> list[list]:
    """
    Esta funcion basicamente agrupa otras dos funciones para poder pasarle una
    matriz ya filtrada a la funcion de ordenar matriz.

    Args:
        Matriz original -que después filtrará

    Return:
        La matriz filtrada y ordenada.
    """
    matriz = fil.filtrar_not_human(matriz)
    matriz = ordenar_matriz(matriz, tipo, parametro)
    return matriz



# [20] ORdenamiento personalizado. 
# Separo razas y ordeno.

def ordenar_personalizado (matriz:list[list])-> list[list]:
    """
    Esta funcion toma una la matriz original; primero la ordena por raza y luego empieza
    a iterar sobre esas mismas razas. Siempre que detecte la misma raza, las agrega a una
    matriz auxiliar y cuando cambie la raza, ordenará de forma DES por poder la matriz auxiliar,
    la suma a la matriz que devolverá luego la función y resetea la auxiliar, para empezar
    con una nueva raza.

    Args:
        La matriz original.

    Return:
        La matriz ordenada por razas (alfabéticamente) y según raza, ordenada de forma
        Des por poder.

    """

    matriz = ordenar_por_raza(matriz)
    indice_raza = encontrar_indices("Raza")

    cantidad_columnas = len(matriz[0])  
    raza_actual = matriz[indice_raza][0]

    
    grupo_actual = [[],[],[],[],[],[],[]]
    matriz_ordenada = [[],[],[],[],[],[],[]]  

    
    for indice_columna in range(cantidad_columnas):
        raza_personaje = matriz[indice_raza][indice_columna]

        if raza_personaje == raza_actual:
            
            for indice_fila in range(len(matriz)):
                grupo_actual[indice_fila].append(matriz[indice_fila][indice_columna])
        else:
            grupo_actual = ordenar_matriz(grupo_actual, tipo = "DES", parametro = "Poder") #Raza distinta, ordeno aux

            
            for indice_fila in range(len(matriz)):
                matriz_ordenada[indice_fila].extend(grupo_actual[indice_fila]) #Sumo a la matriz que returneo
            
            grupo_actual = [[],[],[],[],[],[],[]] #empieza de welta
            for indice_fila in range(len(matriz)):
                grupo_actual[indice_fila].append(matriz[indice_fila][indice_columna])

            raza_actual = raza_personaje #cambio la raza

    
    grupo_actual = ordenar_matriz(grupo_actual, tipo = "DES", parametro = "Poder")
    for indice_fila in range(len(matriz)):
        matriz_ordenada[indice_fila].extend(grupo_actual[indice_fila])


    mensaje = f"""
            Espera un momento, estoy ordenando las razas...🙇‍♂️

            Ordenando cada raza por poder... 💪🤔

                """
    print(mensaje)

    return matriz_ordenada




# [21] primero ordeno por raza -> traspongo


def buscar_indice_mayor_raza(matriz: list[list], indice_columna: int, indice_inicio: int):
    """
    Busca el índice de la fila con la raza alfabéticamente menor (orden ASCII).

    Args:
        la matriz original
        indice de la columna, que siempre termina siendo el de raza
        indice de la fila desde donde empezar la comparación

    Return:
        El índice de la fila con la raza "menor" (ASCII)
    """
    indice_mejor = indice_inicio

    for indice_fila in range(indice_inicio + 1, len(matriz[indice_columna])):
        valor_actual = matriz[indice_columna][indice_fila]
        valor_mejor = matriz[indice_columna][indice_mejor]

        if valor_actual < valor_mejor:  
            indice_mejor = indice_fila

    return indice_mejor


def ordenar_por_raza(matriz: list[list]):
    """
    Ordena la matriz segun los valores ASCII de las razas

    Args:
        matriz: matriz original

    Return:
        matriz ordenada por raza de forma alfabética
    """

    indice_columna = encontrar_indices("Raza")
    cantidad = len(matriz[indice_columna])

    for indice_actual in range(cantidad - 1):
        indice_mejor = buscar_indice_mayor_raza(matriz, indice_columna, indice_actual)

        if indice_mejor != indice_actual:
            for col in range(len(matriz)):
                auxiliar = matriz[col][indice_actual]
                matriz[col][indice_actual] = matriz[col][indice_mejor]
                matriz[col][indice_mejor] = auxiliar

    return matriz


#Traspongo


""" 
matriz = [
    [1,2,3,4], #                1 ->matriz [0][0]   2 -> matriz [0][1]    3-> matriz [0][2]
    [2,3,4,5]  
    [3,5,3,7]] # Traspuesto =   1 ->matriz [0][0]   2 -> matriz [1][0]    3-> matriz [2][0]
"""

def trasponer_matriz(matriz: list[list]) -> list[list]:
    """
    Transpone la matriz para que cada fila sea un personaje. 
    Organiza cada valor de fila en forma de columna, de forma
    que todos los nombres, por ejemplo, quedan en la misma columna.

    Args:
        matriz original (listas por columna)

    Return:
        matriz transpuesta (listas por fila)
    """
    cantidad_filas = len(matriz[0])   
    cantidad_columnas = len(matriz)   

    matriz_transpuesta = []

    for indice_fila in range(cantidad_filas):
        fila_personaje = [] 

        for indice_columna in range(cantidad_columnas):
            fila_personaje.append(matriz[indice_columna][indice_fila])

        matriz_transpuesta.append(fila_personaje)

    return matriz_transpuesta


