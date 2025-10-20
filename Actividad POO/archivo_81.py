class RestauranteTematico_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, tipo_cocina):
        self.nombre = nombre
        self.tipo_cocina = tipo_cocina

    def abrir_restaurante(self):
        print(f"El restaurante temático {self.nombre} especializado en {self.tipo_cocina} ha abierto.")

    def cerrar_restaurante(self):
        print(f"El restaurante temático {self.nombre} ha cerrado por hoy.")

restaurante1 = RestauranteTematico_ELKIN_ALEXIS_MORENO_ROJAS("Sabor del Mundo", "italiana")
restaurante2 = RestauranteTematico_ELKIN_ALEXIS_MORENO_ROJAS("Gastronomía Viva", "mexicana")

restaurante1.abrir_restaurante()
restaurante2.cerrar_restaurante()

