import os
class VentaTick:
    def __init__(self):
        self.NumBoleto = set()
        self.NumBoleto = ""
        self.nom = ""
        self.dia = ""
        self.cantiPersonas = 0
        self.precio = 0
        self.correo = ""
    
    def NumeroBoleto(self):
      while True:
        self.NumBoleto = input("Ingrese el número de reserva: ")

        if os.path.isfile("Ventas.txt"):
            with open("Ventas.txt", "r") as arc:
                lineas = arc.readlines()
                for linea in lineas:
                    if "Numero de boleto : " in linea and self.NumBoleto in linea:
                        print("El número de reserva ya existe.")
                        break
                else:
                    self.NumBoleto = self.NumBoleto
                    break
        else:
            print("El archivo 'Ventas.txt' no existe. Creando archivo...")
            with open("Ventas.txt", "w") as arc:
                print("Archivo 'Ventas.txt' creado exitosamente.")

        print("Favor de ingresar un número nuevo.")


    def listaDias(self):
        disponibles = ["martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]
        print("Dias disponibles: ", disponibles)

    def validarDias(self):
        NoDisponibles = ["lunes"]
        if self.dia.lower() in NoDisponibles:
            print("Lo sentimos el dia lunes el parque se mantiene cerrado.")
            return False
        return True
    
    def cantidadpersonas(self):
        self.cantiPersonas = int(input("Ingrese la cantidad de personas: "))

    def monto(self):
        self.precio = self.cantiPersonas * 5
   
    def informacion(self):
        self.NumeroBoleto()
        self.nom=input("Ingrese el nombre del cliente:")
        self.listaDias()
        self.dia = input("Ingrese el dia de su visita: ")
        while not self.validarDias():
            self.dia = input("Ingrese el dia de su visita: ")
        self.cantidadpersonas()
        self.monto()
        self.correo = input("Ingrese su correo : ")
    
    def guardar(self):
        with open("Ventas.txt", "a") as arc:
            arc.write("Numero de boleto : " + self.NumBoleto + "\n")
            arc.write("Nombre: " + self.nom + "\n")
            arc.write("Dia de visita: " + self.dia + "\n")
            arc.write("Cantidad de personas: " + str(self.cantiPersonas) + "\n")
            arc.write("Precio total: $" + str(self.precio) + "\n")
            arc.write("Correo : " + self.correo + "\n") 
    
    def mostrar(self):
        with open("Ventas.txt", "r") as arc:
            print(arc.read())
    
    def eliminar(self):
     self.NumBoleto = input("Ingrese el número de boleto que desea eliminar: ")
     with open("Ventas.txt", "r") as archivo:
        lineas = archivo.readlines()
        enc = False
        for i, linea in enumerate(lineas):
            if "Numero de boleto : " in linea and self.NumBoleto in linea:
                enc = True
                del lineas[i:i+6]  
                break
        if enc:
            with open("Ventas.txt", "w") as archivo:
                archivo.writelines(lineas)
            print("La venta ha sido eliminada exitosamente.")
        else:
            print("El número de boleto no existe.")
    
    def consultar(self):
        self.NumBoleto = input("Ingrese el número de boleto que desea consultar: ")
        with open("Ventas.txt" , "r") as archivo:
            lineas = archivo.readlines()
            enc = False
            for i, linea in enumerate(lineas):
                if "Numero de boleto : " in linea and self.NumBoleto in linea:
                    enc = True
                    print("Información de la venta:")
                    print(lineas[i:i+6])  
                    break
            if not enc:
                print("El número de boleto no existe.")


    def modificar(self):
        self.NumBoleto = input("Ingrese el numero de boleto: ")
        with open("Ventas.txt", "r") as archivo:
            lineas = archivo.readlines()
            enc = False
            for i, linea in enumerate(lineas):
                if "Numero de boleto : " in linea and self.NumBoleto in linea:
                    enc = True
                    opcion = input("¿Que desea modificar?\n1. Nombre\n2. Día de visita\n3. Cantidad de personas\n4. Correo electrónico\nIngrese el número de opción: ")
                    if opcion == "1":
                        self.nom = input("Ingrese el nuevo nombre:")
                        lineas[i + 1] = "Nombre: " + self.nom + "\n"
                    elif opcion == "2":
                        self.listaDias()
                        self.dia = input("Ingrese el nuevo dia:")
                        lineas[i + 2] = "Dia de visita: " + self.dia + "\n"
                    elif opcion == "3":
                        self.cantidadpersonas()
                        self.monto()
                        lineas[i + 3] = "Cantidad de personas: " + str(self.cantiPersonas) + "\n"
                        lineas[i + 4] = "Precio total: $" + str(self.precio) + "\n"
                    elif opcion == "4":
                        self.correo = input("Ingrese el nuevo correo : ")
                        lineas[i + 5] = "Correo : " + self.correo + "\n"
                    break
            if enc:
                with open("Ventas.txt", "w") as archivo:
                    archivo.writelines(lineas)
            else:
                print("El número de boleto no existe.")

        with open("Ventas.txt", "w") as archivo:
         archivo.writelines(lineas)

def main():
    vt = VentaTick()
    os.system("clear")
    while True:
        print("Bienvenido al sistema de venta de tictes del parque Manuel Antonio")
        print()
        print("1. Realizar venta")
        print("2. Lista de ventas")
        print("3. Modificar ")
        print("4. Eliminar ")
        print("5. Consultar ")
        print("6. Salir")

        op = input("Ingrese una opción: ")

        if op == "1":
            vt.informacion()
            vt.guardar()
            print("Boleto vendido con éxito.")
        elif op == "2":
            vt.mostrar()
        elif op == "3":
            vt.modificar()
        elif op == "4":
            vt.eliminar()
        elif op == "5":
            vt.consultar()
        elif op == "6":
            break
        else:
            print("Opción inválida. Por favor, ingrese nuevamente.")

        print()

    print("¡Hasta luego!")

main()