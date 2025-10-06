from miscellaneous import encontrar_indices
import ordenamiento as ord
import validaciones as val

# [1] Crear la matriz

def crear_matriz(lista_1: list, lista_2: list, lista_3: list, lista_4: list, 
                 lista_5: list, lista_6: list, lista_7: list) -> list[list]:
    """
    Dada una cantidad de listas, la funcion las acomoda en una matriz.

    Args: 
        7 listas con información.
    
    Return:
        Una matriz con las 7 listas organizadas para usarse.
    """

    mi_matriz = [
        lista_1, 
        lista_2, 
        lista_3, 
        lista_4, 
        lista_6, #Inteligencias
        lista_5, #Poder
        lista_7
    ]

    return mi_matriz


# [2] Agregar personaje.

def agregar_personaje (matriz: list[list]) -> list[list]:
    """
    Le pide al usuario una serie de datos a completar para poder
    agregar a un personaje.

    Args:
        Toma la matriz original, creada en el item [1]

    return:
        Devuelve una matriz actualizada con el personaje agregado.
    """
    matriz_actualizada = matriz
    nombre = input("Ingresá el nombre: ")
    alias = input("Ingresá el alias: ")
    raza = input("Ingresá la raza: ")
    genero = input("Ingresá el genero: ")
    poder = val.validar_entero(input_usuario = None, parametro = "Poder")
    inteligencia = val.validar_entero()
    velocidad = val.validar_entero(input_usuario = None, parametro = "Velocidad")



    matriz[0].append(nombre)
    matriz[1].append(alias)
    matriz[2].append(raza)
    matriz[3].append(genero)
    matriz[4].append(inteligencia)
    matriz[5].append(poder)
    matriz[6].append(velocidad)

    return matriz_actualizada



# [3] Existencias

def obtener_existencias(matriz: list[list]) -> int:
    """
    Cuenta la cantidad de elementos en una de las listas de la matriz.
    En este caso, la cantidad de personajes.

    Args:
        La matriz con informacion.

    Return:
        devuelve el número de personajes
    """
    return len(matriz[0])



# [4] Existencias personajes Human

def existencia_humano (matriz: list[list], raza: str = "Human") -> int:
    """
    Esta funcion itera sobre la lista de razas de los personajes y cada vez
    que encuentra un humano, suma 1 al contador.

    Args:
        la matriz y el parámetro a contar.

    Return:
        Las existencias.
    """

    existencias = 0

    for personaje in matriz[2]:
        if raza in personaje:
            existencias += 1
    return existencias


# [5] Existencias personajes NOT Human

def existencia_no_humano (matriz: list[list], raza: str = "Human") -> int:
    """
    Esta funcion itera sobre la lista de razas de los personajes y cada vez
    que encuentra uno que NO es humano, suma 1 al contador.

    Args:
        la matriz y el parámetro a contar.

    Return:
        Las existencias.
    """

    existencias = 0

    for personaje in matriz[2]:
        if not (raza in personaje):
            existencias += 1

    return existencias


# [6] Mostrar detalle.

def mostrar_detalle(matriz: list[list]) -> str:
    """ 
    Esta función devuelve como string los datos de una matriz para que el
    usuario pueda verla.

    Args: 
        Matriz con datos.
    
    Return:
        Esos mismos datos con formato string.
    """
    mensaje = f"""
            Por acá te muestro la matriz👹..
                """

    print(mensaje)
    
    cant_elementos = obtener_existencias(matriz) 
    datos = ""

    for indice_columna in range(cant_elementos):

        for indice_fila in range(len(matriz)):

            datos_str = str(matriz[indice_fila][indice_columna])

            if len(datos_str) > 15:
                datos_str = datos_str[:15] + "…" #Aesthetically pleasing.

            datos = f"{datos}{datos_str}"

            if indice_fila < len(matriz) - 1:
                datos = f"{datos}, "

        datos += "\n"

    print(datos)


# [7] Mostrar solo Saiyan

def mostrar_Saiyan (matriz: list[list]) -> str:
    """
    Dada una matriz, itera sobre las razas y muestra solo los Saiyan.

    Args:
        Matriz con datos de los personajes

    Return:

    """
    cant_elementos = obtener_existencias(matriz)
    datos = ""

    mensaje = f"""
            Buscando personajes Saiyan... 👀

            Ajá! Te los muestro acá ⬇️

                """

    print(mensaje)

    for indice_columna in range(cant_elementos): 
        if "Saiyan" in matriz[2][indice_columna]:  

            for indice_fila in range(len(matriz)):
                datos = f"{datos}{matriz[indice_fila][indice_columna]}"

                if indice_fila < len(matriz) - 1:
                    datos = f"{datos}, "

            datos += "\n"

    print(datos)



# [8] y [9]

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
    elementos = obtener_existencias(matriz)
    numero = 0

    for poder in (range(elementos)):
        numero += matriz[indice][poder]
    
    promedio = numero / elementos
    
    return promedio



def mostrar_con_parametros (matriz: list[list], parametro = "Poder") -> str:
    """ 
    Itera sobre los datos de una matriz (Poder o inteligencia), y según sean 
    mayor a un promedio, los muestra.

    Args:
        La matriz.
        Un parametro seteado a poder (que puede ser otro)

    Return:
        Un string con toda la información.
    """

    datos = ""
    cant_elementos = obtener_existencias(matriz)
    indice = encontrar_indices(parametro)

    mensaje = f"""
            Calculando... 📝

            En base a {parametro}!
            El promedio es de = {promedio(matriz, indice)}
            
            Los personajes con {parametro} mayor al promedio... 🤓
                """

    print(mensaje)
    print("\n")

    for indice_columna in range(cant_elementos):

        if matriz[indice][indice_columna] > promedio(matriz):
            for indice_fila in range(len(matriz)):
                datos = f"{datos}{matriz[indice_fila][indice_columna]}"

                if indice_fila < len(matriz) - 1:
                    datos = f"{datos}, "

            datos += "\n"
        

    print(datos)


def mostrar_detalle_traspuesta(matriz: list[list]) -> str:
    """ 
    Esta funcion devuelve un str que muestra una matriz traspuesta. Va iterando
    por las filas y concatena cada dato en la variable datos.
    Luego de terminar la fila, vuelve a la siguiente

    Args: 
        matriz original, se la traspondrá en la función.
    
    Return:
        Los datos en formato string con truncamiento estético.
    """
    mensaje = f"""
            Trasponiendo matriz...🔀

            Espera, hay que ordenarla..

            Listo! Acá tenér la matriz traspuesta 😈
                        La evil matriz:
                """
    
    print(mensaje)

    matriz = ord.ordenar_por_raza(matriz)
    matriz = ord.trasponer_matriz (matriz)
    
    cant_filas = len(matriz)
    cant_columnas = len(matriz[0])
    datos = ""

    for indice_fila in range(cant_filas):  
        for indice_columna in range(cant_columnas):  
            datos_str = str(matriz[indice_fila][indice_columna])
            
            datos = f"{datos}{datos_str}"

            if indice_columna < cant_columnas - 1:
                datos = f"{datos}, "
        
        datos += "\n"

    print(datos)



