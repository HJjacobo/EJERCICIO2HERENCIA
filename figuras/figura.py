
class Figuras(object):
    
    def __init__(self):
        self.Nombre = ""
        self.color = ""
        
    def leerDatosfigura(self):
        self.nombre = input("nombre:")
        self.color = input("color:")
        
    def mostrarDatosfigura(self):
            print(self.nombre,self.color)