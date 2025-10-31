class Registro:
    def __init__(self, id_registro):
        self.__id_registro = id_registro

    def get_id_registro(self):
        return self.id_registro

    def set_id_registro(self, nuevo_id):
        if nuevo_id>0:
            self.__id_registro = nuevo_id
        else:
            print("El ID debe ser positivo")
