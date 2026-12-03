"""
Ejercicio 3.2.1 — Símbolo de una divisa
Define el diccionario {'Euro': '€', 'Dollar': '$', 'Yen': '¥'}. Pide una divisa, elimina los espacios exteriores de la entrada y muestra su símbolo. Si no está catalogada, informa de ello sin provocar una excepción.
"""

def main():
    diccionario:dict={'Euro': '€', 'Dollar': '$', 'Yen': '¥'}

    entrada: str = input("Escriba divisa: ").strip()
    if entrada not in diccionario:
        print(f"Divisa no disponible:{entrada}")
    else:
        print(diccionario[entrada])

if __name__ == "__main__":
    main()