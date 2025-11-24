""" costo_total = 0  
costo1 = int(input("Ingrese el costo 1: "))
costo2 = int(input("Ingrese el costo 2: "))

costo_total = costo1 * costo2
print(costo_total) """



""" quantity = int(input("Ingrese la cantidad de productos que va a comprar: "))
contador = 1 
suma = 0
for h in range(quantity):
        print(f"El numero del producto es {contador}")
        contador +=1
        num1 = int(input("Ingrese el valor del producto: "))
        suma += num1

        print(f"La suma total de todos los productos es: {suma}")

         """
        
""" age = int(input("INgrese su edad: "))

if age > 17:
    print("es mayor DE edad")

elif age < 18:
    print("menor de edad") 

else:
    print("tas loco papi")

     """

""" 
import random 

print("Pieda,Papel o tijera")
options = ["piedra","papel","tijera"]


while True:
    machine = random.choice(options)
    playerOption = input("Ingrese su opcion: ").lower()
    if playerOption not in options:
        print("Ingrese un opcion valida.")
    
    elif playerOption == machine:
        print("empate")

    elif playerOption == "tijera" and machine == "papel" or playerOption == "piedra" and machine == "tijera" or playerOption == "papel" and machine == "piedra":
        print("Ganaste")
        print(f"la maquina eligio: {machine}")
    else: 
        print("Perdiste")
        print(f"la maquina eligio: {machine}")

    continuar = int(input("ingrese 1.si 2.No"))
    if continuar != 1:
        print("Adios")
    else: 
        print("Hola de vuelta") """


""" numero = int(input("Ingrese un numero: "))
contador = 0

for i in range(numero):
    if i % 2 == 0:
        contador +=1

print(f"la cantidad de numeros pares es:{contador} ") """
""" 
year = int(input("Ingrese su año de nacimiento: "))

result =  2025 - year

print(result) """
""" 
print("count vouels")

frase = input("Ingrese una frase").lower()
vo= "aeiou"
cont = 0
for i in frase:
    if i in vo :
        cont += 1

print (f"su frase tiene {cont} vocales") """


""" num1 = int(input("Ingresa un numero: "))
num2 = int(input("Ingresa un numero: "))
num3 = int(input("Ingresa un numero: "))

if num2 == num1 + 1 and num3 == num2 +1:
    print("consecutivos")
else: 
    print("no lo son ") """

""" numero1 = int(input("Ingrese el numero 1 "))
numero2 = int(input("Ingrese el numero 2 "))
if numero1 % numero2 == 0:
    print(f"El numero {numero1} es multiplo de {numero2}")
else:
    print(f"el numero {numero1} no es multiplo de {numero2}")
     """
""" 
number1 = int(input("Ingrese un numero: "))
number2 = int(input("Ingrese que tabla desea: "))
for i in range (number2):
    print(f"{number1} x {i} = {number1 * i}") """
""" 
number = int(input("Ingrese un numero: "))
if number >= 5 and number <= 10: 
    print(f"el numero esta entre 5 y 10")
else: 
    print(f"el numero no esta entre 5 y 10") """

""" edad = int(input("Ingrese su edad: "))
tiene_documento= input("Ingrese si o no: ").lower()
if edad >= 18 and tiene_documento == "si" or tiene_documento=="SI":
    print("Si entra ")
else:
    print ("No entra ") """

numeroDeNotas = int(input("Ingrese el numero de notas: "))
contador = 1 
suma = 0
for i in range (numeroDeNotas):
    print(f"el numero de notas es {numeroDeNotas}")
    notas =float(input(f"Ingrese la nota numero:  {contador}"))
    contador += 1
    suma += notas 
print(f"El promedio de notas es {suma/notas} ")


if notas > numeroDeNotas:
    print("Hola")

elif numeroDeNotas > notas:
    print("Chao")
