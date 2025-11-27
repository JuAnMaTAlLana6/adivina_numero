import random
numero_secreto = random.randint(1,100)
intentos = 0

print("Adivina el numero entre 1 y 100")

while True:
    numero = int(input("Ingresa el numero: "))
    intentos += 1

    if numero == numero_secreto:
        print(f"Felicidades adivinaste en {intentos}")
        break

    elif numero < numero_secreto:
        print("Muy bajo intenta, con un numero mas alto")
    else:
        print("Muy alto, intenta con un numero mas bajo")
