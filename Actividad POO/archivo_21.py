class Clima_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, temperatura, estado):
        self.temperatura = temperatura
        self.estado = estado

    def mostrar(self):
        print(f"El clima actual es {self.estado} con una temperatura de {self.temperatura}°C.")

    def cambiar(self, nuevo_estado):
        self.estado = nuevo_estado
        print(f"El clima ha cambiado a {self.estado}.")

clima1 = Clima_ELKIN_ALEXIS_MORENO_ROJAS(25, "Soleado")
clima2 = Clima_ELKIN_ALEXIS_MORENO_ROJAS(18, "Nublado")

clima1.mostrar()
clima2.cambiar("Lluvioso")

