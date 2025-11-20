print("=========== BIENVENIDO A RAPIDCAR==========")
print("TARIFA PREESTABLECIDA")
valor_hora = 2000
total = 0
tiempo = float(input("¿cuantas horas llevas en el establecimiento?: "))
if tiempo > 0 and tiempo <= 5:
    total =tiempo * valor_hora
elif tiempo >5:
    print("Tienes una multa de 5000")
    total = (tiempo*valor_hora) + 5000 
else:
    print("numero no permitido")
print(f"valor a pagar de:{int(total)}")  