#3) Siguiendo con el diccionario precios_frutas que resulta luego de 
#ejecutar el código desarrollado en el punto anterior, crear una lista que
#contenga únicamente las frutas sin los precios.
print("Ejercio 1")
precios_frutas={"Banana": 1200, "Ananá": 2500, "Melón": 3000, "Uva": 1450}
precios_frutas.update({"Naranja": 1200, "Manzana": 1500, "Pera": 2300})
print(precios_frutas)
print("Ejercicio 2")
precios_frutas.update({"Banana": 1330, "Manzana": 1700, "Melón": 2800})
print(precios_frutas)
print("Ejercicio 3")
frutas=list(precios_frutas.keys())
print(frutas)