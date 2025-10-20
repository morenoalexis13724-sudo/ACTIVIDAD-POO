class Acuario_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, nombre, num_peces):
        self.nombre = nombre
        self.num_peces = num_peces

    def alimentar_peces(self):
        print(f"En el acuario {self.nombre} se están alimentando {self.num_peces} peces.")

    def limpiar_acuario(self):
        print(f"El acuario {self.nombre} ha sido limpiado.")

acuario1 = Acuario_ELKIN_ALEXIS_MORENO_ROJAS("Oceanos", 50)
acuario2 = Acuario_ELKIN_ALEXIS_MORENO_ROJAS("AquaWorld", 30)

acuario1.alimentar_peces()
acuario2.limpiar_acuario()

