"""
Ejercicio 3.2.2 — Ficha personal
Pide el nombre, la edad, la dirección y el teléfono de una persona y guarda los datos en un único diccionario. La edad debe almacenarse como entero. El teléfono debe conservarse como texto para no perder ceros iniciales. Muestra una frase con la información almacenada.
"""

def main():
    nombre:str= input("Escriba su nombre:")
    edad:int= int(input("Escriba su edad:"))
    direccion:str= input("Escriba su dirección:")
    telefono:str= input("Escriba su telefono:")

    diccionario:dict={"nombre": nombre,"edad":edad,"dirección":direccion,"telefono":telefono}

    print (f"Me llamo {nombre},tengo {edad} años,vivo en {direccion} y mi teléfono es {telefono}")

if __name__ == "__main__":
    main()