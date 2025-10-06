def validar_menu(input_usuario = None):
    """
    Toma el input del usuario para el menú y verifica que sea válido:
    Debe ser un número entero.
    Debe estar entre 1 y 22 inclusive.
    Si no lo es, vuelve a pedir el dato hasta que lo sea.
    
    Args: 
        un dato dado por el usuario

    Return: 
        un dato válido.
    
    """
    if input_usuario is None:
        input_usuario = input("\n           Seleccioná una opción: ")


        if not input_usuario.isdigit():
            print("Dato debe ser un número entero, volvé a intentar.")
            return validar_menu()


        input_usuario = int(input_usuario)


        if not (1 <= input_usuario <= 22):
            print("Número no válido. Intenta con un valor del 1 al 22!")
            return validar_menu()

    return input_usuario



def validar_entero (input_usuario = None, parametro = "Inteligencia"):
    """
    Valida que el dato sea un entero.

    
    Args: 
        un dato dado por el usuario

    Return: 
        un dato válido.
    """

    if input_usuario is None:
        if parametro == "Inteligencia":
            input_usuario = input("Ingresa la inteligencia: ")
        elif parametro == "Poder":
            input_usuario = input("Ingresa el poder: ")
        elif parametro == "Velocidad":
            input_usuario = input("Ingresa la velocidad: ")

    if not input_usuario.isdigit():
        print("Dato debe ser un número entero, volvé a intentar.")
        return validar_menu()

    return input_usuario