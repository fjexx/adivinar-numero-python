import random

intentos_usuario = []

print("**Adivina el número**")

while True:
    #Numero minimo
    minimo_str = input("Ingrese el número mínimo: ").strip()
    if minimo_str == "":
        print("No puedes dejarlo vacío")
        continue
    try: 
        minimo = int(minimo_str)
    except ValueError:
        print("Ingrese un número válido.")
        continue

    #Numero maximo
    maximo_str = input("Ingrese el número máximo: ").strip()
    if maximo_str == "":
        print("No puedes dejarlo vacío")
        continue
    try: 
        maximo = int(maximo_str)
    except ValueError:
        print("Ingrese un número válido.")
        continue
    
    if minimo < maximo:
        break
    else:
        print("El N° mínimo debe ser menor que el máximo.")


intentos = max(3, (maximo - minimo) // 7)
num_random = random.randint(minimo, maximo)

while intentos > 0:

    intento_usuario_str = input(f"Ingresa un número entre {minimo}-{maximo}: ").strip()

    if intento_usuario_str == "":
        print("No puedes dejarlo vacío.")
        continue
    
    try:
        intento_usuario = int(intento_usuario_str)
    except ValueError:
        print("Ingresa un número válido")
        continue

    if intento_usuario < minimo or intento_usuario > maximo:
        print(f"El número debe estar entre {minimo}-{maximo}.")
        continue

    intentos_usuario.append(intento_usuario)
    intentos -= 1

    if intento_usuario > num_random:
        print("¡Te has pasado! El número a adivinar es menor.")
        
        continue

    elif intento_usuario < num_random:
        print("¡Te quedaste corto! El número a adivinar es mayor.")
        

    else:
        print(f"Has acertado, el número era {num_random}")
        break

    if intentos > 0:
        print(f"Te quedan {intentos} intentos.")
    else:
        print(f"Perdiste, el número era: {num_random}")
        break
    
print(f"Usaste {len(intentos_usuario)} intentos.")

print("Tus intentos fueron:")
for intento in intentos_usuario:
    print(intento)