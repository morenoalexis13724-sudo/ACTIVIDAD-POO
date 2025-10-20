class Cocina_ELKIN_ALEXIS_MORENO_ROJAS:
    def __init__(self, tipo, utensilios):
        self.tipo = tipo
        self.utensilios = utensilios

    def preparar_comida(self):
        print(f"En la cocina {self.tipo} se están usando {self.utensilios} para preparar la comida.")

    def limpiar(self):
        print(f"La cocina {self.tipo} ha sido limpiada después de cocinar.")

cocina1 = Cocina_ELKIN_ALEXIS_MORENO_ROJAS("Moderna", "ollas y sartenes")
cocina2 = Cocina_ELKIN_ALEXIS_MORENO_ROJAS("Tradicional", "cucharones y cazuelas")

cocina1.preparar_comida()
cocina2.limpiar()

