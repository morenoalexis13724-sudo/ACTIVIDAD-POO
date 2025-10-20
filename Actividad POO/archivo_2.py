class Auto_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, marca, color):
        self.marca = marca
        self.color = color

    def arrancar(self):
        print(f"El auto {self.marca} está arrancando.")

    def detener(self):
        print(f"El auto {self.marca} se ha detenido.")

auto1 = Auto_ELKIN_ALEXIS_MORENO_ROJAS("Toyota", "Rojo")
auto2 = Auto_ELKIN_ALEXIS_MORENO_ROJAS("Chevrolet", "Azul")

auto1.arrancar()
auto2.detener()


