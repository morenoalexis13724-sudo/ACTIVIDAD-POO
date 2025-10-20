class Cometa_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, color):
        self.nombre = nombre
        self.color = color

    def volar(self):
        print(f"El cometa {self.nombre} de color {self.color} está volando alto en el cielo.")

    def aterrizar(self):
        print(f"El cometa {self.nombre} de color {self.color} ha aterrizado.")

cometa1 = Cometa_ELKIN_ALEXIS_MORENO_ROJAS("Viento Alegre", "Rojo")
cometa2 = Cometa_ELKIN_ALEXIS_MORENO_ROJAS("Cielo Azul", "Azul")

cometa1.volar()
cometa2.aterrizar()

