#referenciar a las clases
from figuras.triangulo import Triangulo
from figuras.circulo import Circulo

def main():
    
    exa = Triangulo() 
    exa.leerDatosfigura()
    exa.leerDatostriangulo() 
    print("********************") 
    exa.mostrarDatostriangulo() 
    
    ci = Circulo()
    ci.leerDatosfigura()
    ci.leerDatoscirculo()
    ci.mostrarDatoscirculo()
    ci.mostrarDatosfigura()
    
        

if __name__ == "__main__":
        main()