print("Inventario")

Name = str(input("Ingrese el nombre del producto: "))
price = float(input("Ingrese el precio del producto: "))
quantity = int(input("Ingrese la cantidad del producto: "))

if type(price) != float:
    print("no es un valor decimal")