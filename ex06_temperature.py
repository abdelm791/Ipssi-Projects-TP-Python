saisie = input("Température à convertir (ex. 45F, 102C) : ").strip()

valeur = float(saisie[:-1])
unite = saisie[-1].upper()

if unite == "F":
    celsius = (valeur - 32) * 5 / 9
    print(f"La température en Celsius est de {celsius:.0f} degrés.")
elif unite == "C":
    fahrenheit = valeur * 9 / 5 + 32
    print(f"La température en Fahrenheit est de {fahrenheit:.0f} degrés.")
else:
    print("Unité invalide : terminez la saisie par F ou C.")