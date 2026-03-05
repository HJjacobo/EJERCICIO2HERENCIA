
from figuras.figura import Figuras

class Triangulo(Figuras):
    def __init__(self):
            super().__init__()
            self.base = ""
            self.altura = ""
            self.area = ""
            
    def leerDatostriangulo(self):
            self.base = int(input("base: "))
            self.altura = int(input("altura: "))
            self.area = (self.base*self.altura)
            
    def mostrarDatostriangulo(self):
            print(self.base)
            print(self.altura)
            print(self.area)
