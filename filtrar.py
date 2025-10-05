from miscellaneous import encontrar_indices


def promedio (matriz: list[list], indice = 5) -> float:
    """
    Suma todos los valores (int) de una lista predeterminada y calcula
    el promedio. Utilizaré esta funcion para el promedio de dos puntos.

    Args:
        La matriz con los datos
        Un indice seteado a 5 por default.

    return:
        El promedio.
    """
    elementos = len(matriz[0])
    numero = 0

    for poder in (range(elementos)):
        numero += matriz[indice][poder]
    
    promedio = numero / elementos
    
    return promedio




# [10] Filtrar Menor velocidad:

def obtener_dator_filtrados(matriz_original, matriz_filtrada, indice_col):
    """
    Itera sobre las listas de la matriz con un índice de columna predeterminado
    y va agregando los valores de esa columba a listas nuevas de una matriz filtrada.

    Args:
        La matriz original.
        La matriz que está armándose con los datos filtrados.
        El índice de la columna.
    
    Return:
        Una matriz con una columna nueva.
    """
    for indice_fila in range(len(matriz_original)):
                dato = matriz_original[indice_fila][indice_col]
                matriz_filtrada[indice_fila].append(dato)


def filtrar_velocidad(matriz):
    """
    Esta funcion empieza iterando por cada columna de la matriz, si cumplen que
    la velocidad es menor al promedio de velocidad de todos, se envía el índice a una
    nueva función que hace append a la información.

    Args:
        La matriz original.
    
    Return:
        Una matriz filtrada.
    """

    matriz_filtrada = [
        [],[],[],[],[],[],[]
    ]

    indice = encontrar_indices("Velocidad")
    promedio_velocidad = promedio(matriz, indice = 6)
    print(f"            El promedio de velocidad es: {promedio_velocidad}") #Promedio toma poder as default
    print("\n")

    for indice_columna in range(len(matriz[0])):
        if promedio_velocidad > matriz[indice][indice_columna]:
            obtener_dator_filtrados(matriz, matriz_filtrada, indice_columna)

    return matriz_filtrada



# [11] Filtrar Débiles -- buscar menor poder de la raza Saiyan.

#Busco Saiyan y saco el menor poder.
def minimo_poder_saiyan (matriz: list[list]) -> int:
    """
    La función itera sobre las columnas de la matriz, con el índice de las razas.
    Primero comprueba que la raza sea Saiyan, y luego busca el menor poder entre los
    personajes.

    Args:
        La matriz
    
    Return:
        El poder mínimo entre los Saiyan
    """

    minimo = None
    indice_raza = encontrar_indices("Raza")
    indice_poder = encontrar_indices ("Poder")

    for indice_personaje in range(len(matriz[0])):
        current_raza = matriz[indice_raza][indice_personaje]

        if "Saiyan" in current_raza:

            if minimo == None:
                minimo = matriz[indice_poder][indice_personaje]
            elif minimo > matriz[indice_poder][indice_personaje]:
                 minimo = matriz[indice_poder][indice_personaje]

    return minimo


#Filtro por los pjs que tengan menos que ese poder


def filtrar_menor_poder(matriz):
    """
    Itera por cada columna de la matriz, si cumplen que el poder es menor al
    minimo de los saiyan, se envía el índice a una nueva función que hace 
    append a la información.

    Args:
        La matriz original.
    
    Return:
        Una matriz filtrada -> personajes con poder menos al de os saiyan
    """

    matriz_filtrada = [
        [],[],[],[],[],[],[]
    ]

    indice = encontrar_indices("Poder")
    minimo = minimo_poder_saiyan(matriz)

    mensaje = f"""
            Calculando mínimo... 🧮🧮
            El poder mínimo entre los Saiyan = {minimo} 💫

            Los personajes con menor poder a este son:
                """

    print(mensaje)
    



    for indice_columna in range(len(matriz[0])):

        if minimo > matriz[indice][indice_columna]:
            obtener_dator_filtrados(matriz, matriz_filtrada, indice_columna)

    return matriz_filtrada



# [12] Filtrar No-Binario Veloces

def filtrar_nobinario_veloces (matriz):
    """
    Itera sobre columnas. Primero comprueba ue el personaje sea no-binario, luego
    compara con el promedio de velocidad y si es mayor, lo envía a la funcion
    para agregar en la matriz filtrada.

    Args:
        La matriz original.
    
    Return:
        Una matriz filtrada -> No-binarios con velocidad mayor al promedio
    """

    matriz_filtrada = [
        [],[],[],[],[],[],[]
    ]
    
    indice_genero = encontrar_indices("Genero")
    indice_velocidad = encontrar_indices("Velocidad")
    promedio_velocidad = promedio(matriz, indice = 6)

    mensaje = f"""
            Buscando personajes No-Binarios ...🔎
            El promedio de velocidad es = {promedio_velocidad} 🏃💨

            La matriz con los personajes no-binarios más veloces, entonces??
            Te la dejo por acá...🙂‍↕️
                """

    print(mensaje)


    for indice_columna in range(len(matriz[0])):

        if "No-Binario" in matriz[indice_genero][indice_columna]:

            if promedio_velocidad < matriz[indice_velocidad][indice_columna]:
                obtener_dator_filtrados(matriz, matriz_filtrada, indice_columna)

    return matriz_filtrada


# [13] Promedios Inteligencia:

def filtrar_android(matriz: list[list]) -> list[list]:
    """
    Esta función simplemente filtra si los personajes son androids.

    Args:
        La matriz original

    Return:
        La matriz filtrada -> solo los androids.
    """
    matriz_filtrada = [
        [],[],[],[],[],[],[]
    ]
    
    indice_raza = encontrar_indices("Raza")
    
    for indice_columna in range(len(matriz[0])):

        if "Android" in matriz[indice_raza][indice_columna]:
            obtener_dator_filtrados(matriz, matriz_filtrada, indice_columna)

    return matriz_filtrada

def devolver_promedios(matriz):
    matriz = filtrar_android(matriz)
    indice_inteligencia = encontrar_indices("Inteligencia")
    indice_poder = encontrar_indices ("Poder")

    promedio_inteligencia = promedio(matriz, indice = indice_inteligencia)
    promedio_poder = promedio(matriz, indice = indice_poder)

    mensaje = f"""
            Personajes de raza Android encontrados!🤖
            CALCULANDO...


            Promedio de inteligencia 💭​ = {promedio_inteligencia}
            Promedio de poder 💪 = {promedio_poder}
                """

    print(mensaje)


# [14] Filtrar Kryptonian

def filtrar_mayor_igual(matriz, promedio):
    """
    Funcion que dada una matriz y un promedio, filtra los personajes
    que tienen mayor o igual poder al promedio.

    Args:
        Una matriz
        un promedio.

    Return:
        Una matriz filtrada con los personajes con poder mayor al
        promedio.
    
    """

    matriz_filtrada = [
        [],[],[],[],[],[],[]
    ]

    indice = encontrar_indices("Poder")
        
    for indice_columna in range(len(matriz[0])):
        if promedio <= matriz[indice][indice_columna]:
            obtener_dator_filtrados(matriz, matriz_filtrada, indice_columna)

    return matriz_filtrada

def filtrar_kryptonian(matriz: list[list]) -> list[list]:
    """
    Esta funcion solo creará un a nueva matriz solo de kryptonianos.

    Args:
        La matriz original

    Return:
        La matriz filtrada -> solo los kryptonian.
    """

    matriz_kryp = [[],[],[],[],[],[],[]]
    matriz_non_kryp = [[],[],[],[],[],[],[]]

    indice = encontrar_indices("Raza")

    for indice_columna in range(len(matriz[0])):

        if "Kryptonian" in matriz[indice][indice_columna]:
            obtener_dator_filtrados(matriz, matriz_kryp, indice_columna)
        else:
            obtener_dator_filtrados(matriz,matriz_non_kryp, indice_columna)
    
    
    promedio_kryp = promedio(matriz_kryp)
    matriz_non_kryp = filtrar_mayor_igual(matriz_non_kryp, promedio_kryp)

    mensaje = f"""
            Buscando Kryptonians... 🤔

            Promedio de poder de los kryptonians = {promedio_kryp}

            Dado este dato, te dejo la matriz de los demás personajes,
            según sean más o igual de fuertes!📌
                """

    print(mensaje)

    return matriz_non_kryp


# [15] Filtrar Saiyan Power

def ecuacion_ataque(matriz: list[list]) -> float:
    """
    Hace la ecuacion: (promedio poder + promedio inteligencia + promedio velocidad) / 3
    para poder usar.

    Args:
        La matriz a sacar cuentita.
    
    Return:
        el ataque con la ecuacion.
    """

    poder = encontrar_indices("Poder")
    inteligencia = encontrar_indices("Inteligencia")
    velocidad = encontrar_indices("Velocidad")

    ataque = (promedio(matriz, poder) + promedio (matriz, inteligencia) + promedio(matriz, velocidad)) /3

    return ataque

def filtrar_saiyan(matriz: list[list]) -> list[list]:
    """
    Funcion que filtra solo los saiyan.

    Args:
        La matriz original.
    
    Return:
        La matriz solo con los Saiyan
    """
    matriz_saiyan = [[],[],[],[],[],[],[]]
    
    indice = encontrar_indices("Raza")
    
    for indice_columna in range(len(matriz[0])):

        if "Saiyan" in matriz[indice][indice_columna]:
            obtener_dator_filtrados(matriz, matriz_saiyan, indice_columna)
        
    return matriz_saiyan




def filtrar_ataque(matriz: list[list]) -> list[list]:
    """
    Esta funcion itera por las columnas de la matriz, por cada una, compara el
    promedio de ataque de los saiyan con el promdio individual de cada personaje,
    muestra los que están por debajo

    Args:
        La matriz original

    Return:
        Matriz filtrada con los personajes con menor ataque al promedio de ataque
        de los saiyan
    """

    matriz_Saiyan = filtrar_saiyan(matriz)
    ataque_saiyan = ecuacion_ataque(matriz_Saiyan)

    matriz_filtrada = [[],[],[],[],[],[],[]]
    indice = encontrar_indices("Raza")
    poder = encontrar_indices("Poder")
    inteligencia = encontrar_indices("Inteligencia")
    velocidad = encontrar_indices("Velocidad")
    
    for indice_columna in range(len(matriz[0])):
        
        cuenta = (matriz[poder][indice_columna] + matriz[inteligencia][indice_columna]
                  + matriz[velocidad][indice_columna]) /3
        
        if cuenta < ataque_saiyan or not("Saiyan" in matriz[indice][indice_columna]):
            obtener_dator_filtrados(matriz, matriz_filtrada, indice_columna)

    mensaje = f"""
            Calculando...🧮🧮

            El ataque en promedio de los Saiyan es: {ataque_saiyan} 💪
                """
    print(mensaje)

    return matriz_filtrada




# AUX
def filtrar_not_human(matriz):
    """
    Esta función simplemente filtra si los personajes no son humanos

    Args:
        La matriz original

    Return:
        La matriz filtrada -> solo los personajes que no son humanos
    """
    matriz_filtrada = [[],[],[],[],[],[],[]]
    
    indice_raza = encontrar_indices("Raza")
    
    for indice_columna in range(len(matriz[0])):

        if not ("Human" in matriz[indice_raza][indice_columna]):
            obtener_dator_filtrados(matriz, matriz_filtrada, indice_columna)

    return matriz_filtrada





