class Restaurante_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, tipo_comida):
        self.nombre = nombre
        self.tipo_comida = tipo_comida

    def abrir(self):
        print(f"El restaurante {self.nombre} de comida {self.tipo_comida} está abierto.")

    def cerrar(self):
        print(f"El restaurante {self.nombre} de comida {self.tipo_comida} ha cerrado por hoy.")

rest1 = Restaurante_ELKIN_ALEXIS_MORENO_ROJAS("La Parrilla", "colombiana")
rest2 = Restaurante_ELKIN_ALEXIS_MORENO_ROJAS("SushiGo", "japonesa")

rest1.abrir()
rest2.cerrar()

