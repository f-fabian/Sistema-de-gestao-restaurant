from funciones.agregar_plato import agregar_plato

products = []

creme_abobora = agregar_plato()
products.append(creme_abobora)

print(creme_abobora.name)
print(creme_abobora.category)
print(creme_abobora.description)
print(creme_abobora.price)
