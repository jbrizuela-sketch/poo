from registro import Registro
class Pais(Registro):
    def __init__(self, id_registro, nombre_nacionalidad, tipo_nacionalidad):
        super().__init__(id_registro)
        self.__nombre_nacionalidad = nombre_nacionalidad
        self.__tipo_nacionalidad = tipo_nacionalidad

    def get_nombre_nacionalidad(self):
        return self.__nombre_nacionalidad

    def set_nombre_nacionalidad(self, nombre_nacionalidad):
        if self.__nombre_nacionalidad!="":
            self.__nombre_nacionalidad = nombre_nacionalidad
        else:
            print("El nombre de la nacionalidad no puede estar vacio")

    def get_tipo_nacionalidad(self):
        return self.__tipo_nacionalidad

    def set_tipo_nacionalidad(self, tipo_nacionalidad):
        self.__tipo_nacionalidad = tipo_nacionalidad    

    def mostrar_info(self):
        print(F"Id: {self.get_id()}, nombre: {self.__nombre_nacionalidad} y tipo de nacionalidad: {self.__tipo_nacionalidad}")  