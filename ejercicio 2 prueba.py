
plan_mensual = 50000
entrenador_personal = 15000

edad = int(input("Ingrese su edad: "))
membresia = input("Ingrese su tipo de membresia(basic, standard, premium o gold): ")
descuento_plan = 0
if edad <= 25:
    if membresia in ["gold", "premium"]:
        descuento_plan = 0.20
    elif membresia in ["basic", "standar"]:
        descuento_plan = 0.10
    
elif 26 <= edad <= 50:
    if membresia in ["premium", "gold"]:
        descuento_plan = 0.15
    elif membresia in ["basic", "standar"]:
        descuento_plan = 0.08

if edad >= 50:
    descuento_plan = 0
valor_plan = int (plan_mensual * (1 - descuento_plan))

descuento_entrenador = 0
if membresia in ["premium", "gold"]:
    descuento_entrenador += 0.12
    if edad >= 45:
        descuento_entrenador += 0.05
valor_entrenador = int(entrenador_personal * (1 - descuento_entrenador))
print("El valor del plan mensual es: ", valor_plan)
print("El valor del entrenador personal es: ", valor_entrenador)








    