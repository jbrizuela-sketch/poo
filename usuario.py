class Usuario:
    def __init__(self, nombre, email, dni, user, password):
        self.nombre = nombre
        self.email = email
        self.dni = dni
        self.user = user
        self.password = password

    def nombre_valido(self, nombre):
        if nombre.isdigit() == False and len(nombre)>=1:
            return True
        else:
            return False
        
    def dni_valido(self, dni):
        if dni.isdigit() == True and len(dni)==8:
            return True
        else:
            return False
        
    def usuario_valido(self, user):
        if len(user)>1 and user.isalnum() == True:
            return True
        else:
            return False
        
    def contrasena_valida(self, user, password):
        longitud = False
        mayuscula = False
        minuscula = False
        numero = False
        if len(password)>=8:
            longitud=True
        for contra in password:
            if contra.isupper():
                mayuscula=True
            if contra.islower():
                minuscula=False
            if contra.isdigit():
                numero=True
        if longitud and mayuscula and minuscula and numero:
            return True
        else:
            return False
        
    def email_valido(self, email):
        if len(email)>=1 and ("@pioix.edu.ar" in email or "@gmail.com" in email):
            return True
        else:
            return False
        
    def registrarse(self):
        nombre = input("ingresa tu nombre: ")
        while self.nombre_valido(nombre)==False:
            nombre=input("Nombre invalido. Reingresalo.")
        
        dni = input("ingresa tu Dni: ")
        while self.dni_valido(dni)==False:
            dni=input("Dni invalido. Reingresalo.")

        email = input("ingresa tu email: ")
        while self.email_valido(email)==False:
            email=input("Email invalido. Reingresalo.")

        user = input("ingresa tu usuario: ")
        while self.usuario_valido(user)==False:
            user=input("Usuario invalido. Reingresalo.")

        password = input("ingresa tu contraseña: ")
        while self.contrasena_valida(password)==False:
            password=input("Contrasena invalida. Reingresala.")

        self.nombre=nombre
        self.dni=dni
        self.email=email
        self.user=user
        self.password=password

        print("Registro hecho.")

    def iniciar_sesion(self):
        usuario_ingresado = input("Usuario: ")
        while usuario_ingresado != self.user:
            usuario_ingresado = input("Usuario: ")

        contrasena_ingresada = input("Contraseña: ")
        while contrasena_ingresada != self.password:
            contrasena_ingresada = input("Contraseña: ")

        print("Inicio de sesion hecho.")