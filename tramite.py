from registro import Registro
class Tramite(Registro):
    def __init__(self, id_registro, anio, cantidad, pais):
        super().__init__(id_registro) 
        self.__anio = anio
        self.__cantidad = cantidad
        self.__pais = pais 

    def get_anio(self):
        return self.__anio

    def set_anio(self, nuevo_anio):
        if nuevo_anio>=1900 and nuevo_anio<=2100:
            self.__anio = nuevo_anio
        else:
            print("El año debe estar entre 1900 y 2100.")

    def get_cantidad(self):
        return self.__cantidad

    def set_cantidad(self, nueva_cantidad):
        if nueva_cantidad >= 0:
            self.__cantidad = nueva_cantidad
        else:
            print("La cantidad debe ser positiva.")

    def get_pais(self):
        return self.__pais

    def set_pais(self, nuevo_pais):
        self.__pais = nuevo_pais

    def mostrar_info(self):
        print(f"ID trámite: {self.get_id()}, año: {self.__anio}, cantidad: {self.__cantidad} y país: {self.__pais}")
