

def encontrar_indices (dato: str) -> int:
    """
    Dado el nombre de lo que el usuario quiera buscar, devuelve el índice correspondiente
    a la fila de la matriz.

    Args: 
        Dato a buscar

    Return:
        El índice del dato a buscar en la matriz. 
    """
    
    indice = None

    match dato:
        case "Nombre":
            indice = 0
        case "Alias":
            indice = 1
        case "Raza":
            indice = 2
        case "Genero":
            indice = 3
        case "Inteligencia":
            indice = 4
        case "Poder":
            indice = 5
        case "Velocidad":
            indice = 6



    return indice

