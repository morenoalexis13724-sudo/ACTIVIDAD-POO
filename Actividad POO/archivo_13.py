class Reloj_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, marca, tipo):
        self.marca = marca
        self.tipo = tipo

    def mostrar_hora(self):
        print(f"El reloj {self.marca} de tipo {self.tipo} está mostrando la hora actual.")

    def alarma(self):
        print(f"El reloj {self.marca} de tipo {self.tipo} ha activado la alarma.")

reloj1 = Reloj_ELKIN_ALEXIS_MORENO_ROJAS("Casio", "digital")
reloj2 = Reloj_ELKIN_ALEXIS_MORENO_ROJAS("Rolex", "analógico")

reloj1.mostrar_hora()
reloj2.alarma()

