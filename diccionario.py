alumno = {"nombre": "Lucía", "edad": 19}
alumno["curso"] = "2.º DAW"
print(alumno["nombre"])
for clave, valor in alumno.items():
    print(clave, "->", valor)