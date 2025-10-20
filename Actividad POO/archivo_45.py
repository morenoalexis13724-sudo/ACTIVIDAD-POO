class Laboratorio_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, especialidad):
        self.nombre = nombre
        self.especialidad = especialidad

    def realizar_experimento(self):
        print(f"El laboratorio {self.nombre} está realizando un experimento de {self.especialidad}.")

    def limpiar_area(self):
        print(f"El laboratorio {self.nombre} ha limpiado su área de trabajo.")

lab1 = Laboratorio_ELKIN_ALEXIS_MORENO_ROJAS("BioLab", "Biología")
lab2 = Laboratorio_ELKIN_ALEXIS_MORENO_ROJAS("QuimLab", "Química")

lab1.realizar_experimento()
lab2.limpiar_area()

