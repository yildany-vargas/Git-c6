def login():
    
    inicio = {
        "usuario": "admin",
        "contraseña": 123
    }

    usuario = input("ingrese su nombre de usuario:")
    contraseña = int(input("ingrese su contraseña:"))

    if usuario == inicio["usuario"] and contraseña == inicio["contraseña"]:
        print("ingreso exitoso, bienvenido", usuario, "!")
    else:
        print("credenciales no existen, inténtalo de nuevo")

login()

