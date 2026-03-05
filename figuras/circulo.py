from figuras.figura import Figuras

class Circulo(Figuras):
    def __init__(self):
            super().__init__()
            self.radio = ""
            
    def leerDatoscirculo(self):
            self.radio = int(input("radio: "))
            self.radio = 3.1416 * (self.radio ** 2)   
    def mostrarDatoscirculo(self):
            print(self.radio)