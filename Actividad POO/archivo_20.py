class Universidad_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, ciudad):
        self.nombre = nombre
        self.ciudad = ciudad

    def iniciar_clases(self):
        print(f"La universidad {self.nombre} en {self.ciudad} ha iniciado clases.")

    def graduar_estudiantes(self):
        print(f"La universidad {self.nombre} ha realizado una ceremonia de graduación.")

uni1 = Universidad_ELKIN_ALEXIS_MORENO_ROJAS("Universidad Central", "Bogotá")
uni2 = Universidad_ELKIN_ALEXIS_MORENO_ROJAS("Universidad del Norte", "Barranquilla")

uni1.iniciar_clases()
uni2.graduar_estudiantes()
