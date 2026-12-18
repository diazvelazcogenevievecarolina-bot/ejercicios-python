nombre = input("¿Cómo te llamas? ").strip()
ciudad = input("¿De dónde eres? ").strip()

if nombre:
    print(f"Hola, {nombre}. ¡Qué gusto saludarte!")
    if ciudad:
        print(f"Qué chévere que seas de {ciudad}.")
else:
    print("Hola, invitado.")
