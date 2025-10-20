class Hospital_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, especialidad):
        self.nombre = nombre
        self.especialidad = especialidad

    def admitir_paciente(self):
        print(f"El hospital {self.nombre}, especializado en {self.especialidad}, ha admitido un paciente.")

    def dar_alta(self):
        print(f"El hospital {self.nombre} ha dado de alta a un paciente recuperado.")

hospital1 = Hospital_ELKIN_ALEXIS_MORENO_ROJAS("Santa María", "Pediatría")
hospital2 = Hospital_ELKIN_ALEXIS_MORENO_ROJAS("La Paz", "Cardiología")

hospital1.admitir_paciente()
hospital2.dar_alta()

