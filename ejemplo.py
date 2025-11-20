#supermercado Ahorro MAX
PRODUCT = 2000
while True:
    try:
        print("=========BIENVENIDO A AHORRO MAX=========")
        amount = int(input("Digita la cantidad de productos que deseas llevar: "))
        if amount < 0:
            print("Ingrese un valor valido porfavor...")
            continue
        elif amount < 10:
            print("No aplicas para el descuento")
        elif amount >= 10 and amount <30 :
            discount_percentage = 0.05
            print("Tienes un descuento del 5%")
        elif amount >= 30:
            discount_percentage = 0.10
            print("Tienes un descuento del 10% en tus productos")
        total_cost = PRODUCT*amount
        total_cost = total_cost * (1 - discount_percentage)
        print(f"el valor total de todos tus productos son: {total_cost}")
        break
    except ValueError:
        print("Digite valores validos!!")
print("GRACIAS POR VISITAR AHORRO MAX")
