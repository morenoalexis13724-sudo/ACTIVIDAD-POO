class Perro_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, raza):
        self.nombre = nombre
        self.raza = raza

    def ladrar(self):
        print(f"El perro {self.nombre} de raza {self.raza} está ladrando.")

    def correr(self):
        print(f"El perro {self.nombre} de raza {self.raza} está corriendo feliz.")

perro1 = Perro_ELKIN_ALEXIS_MORENO_ROJAS("Rocky", "Labrador")
perro2 = Perro_ELKIN_ALEXIS_MORENO_ROJAS("Toby", "Pug")

perro1.ladrar()
perro2.correr()

