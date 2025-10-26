from clases.clases_base import Dishes

def agregar_plato():
    ingredients = []

    while True:
        name = input("\nNombre del plato:('Q' para salir)\n")
        if name.upper() == 'Q':
            return

        check = input(f"\n'{name}' es correcto? (S/N)\n")
        if check.upper() == 'N':
            continue
        elif check.upper() == 'S':
            break
        else:
            msg = "Opcion incorrecta. Intente nuevamente\n"
            print(msg)

    while True:
        category = input("\nCategoria del plato:('Q' para salir)\n")
        if category.upper() == 'Q':
            return

        check = input(f"\n'{category}' es correcto? (S/N)\n")
        if check.upper() == 'N':
            continue
        elif check.upper() == 'S':
            break
        else:
            msg = "Opcion incorrecta. Intente nuevamente\n"
            print(msg)

    while True:
        description = input("\nDescripcion del plato:('Q' para salir)\n")
        if description.upper() == 'Q':
            return

        check = input(f"\n'{description}' es correcto? (S/N)\n")
        if check.upper() == 'N':
            continue
        elif check.upper() == 'S':
            break
        else:
            msg = "Opcion incorrecta. Intente nuevamente\n"
            print(msg)

    while True:
        actual = input("\nIngredientes del plato: ('Q' para salir)\n")
        if actual.upper() == 'Q':
            break

        check = input(f"\n'{actual}' es correcto? (S/N)\n")
        if check.upper() == 'N':
            continue
        elif check.upper() == 'S':
            ingredients.append(actual)
            continue
        else:
            msg = "Opcion incorrecta. Intente nuevamente\n"
            print(msg)
    
    while True:
        price = input("\nPrecio del plato:('Q' para salir)\n")
        if price.upper() == 'Q':
            return

        check = input(f"\n'{price}' es correcto? (S/N)\n")
        if check.upper() == 'N':
            continue
        elif check.upper() == 'S':
            break
        else:
            msg = "Opcion incorrecta. Intente nuevamente\n"
            print(msg)
            
    new_dish = Dishes(name, category, description, ingredients, price)
    return new_dish