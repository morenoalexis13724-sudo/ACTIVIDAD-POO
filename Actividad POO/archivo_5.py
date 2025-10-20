class Estudiante_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, grado):
        self.nombre = nombre
        self.grado = grado

    def estudiar(self):
        print(f"El estudiante {self.nombre} está estudiando para el grado {self.grado}.")

    def descansar(self):
        print(f"El estudiante {self.nombre} está descansando después de estudiar.")

est1 = Estudiante_ELKIN_ALEXIS_MORENO_ROJAS("Carlos", "10°")
est2 = Estudiante_ELKIN_ALEXIS_MORENO_ROJAS("Sofía", "11°")

est1.estudiar()
est2.descansar()

