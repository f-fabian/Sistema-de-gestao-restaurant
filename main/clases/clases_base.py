""" Clases de comidas """

class Dishes:
    """ Base class for all the restaurant dishes """
    def __init__(self, name, category, description, ingredients, price):
        self.name = name
        self.category = category
        self.description = description
        self.ingredients = ingredients
        self.price = price

    def show_description(self):
        """ Shows the description of the dish"""
        msg = f"Name:\n\t{self.name.title()}\nCategory:\n\t" \
            f"{self.category.title()}\nIngredients:"
        print(msg)

        """ Ingredients formated for output """
        [print(f"\t{x.title()}") for x in self.ingredients]
        
        msg = f"Price:\n\t{self.price}€\nDescription:\n\t{self.description}"
        print(msg)


class Drinks:
    """ Base class for all the restaurant drinks """
    def __init__(self, name, glass, ingredients, garnish, 
                 procedure, price):
        self.name = name
        self.glass = glass
        self.ingredients = ingredients
        self.garnish = garnish
        self.procedure = procedure
        self.price = price

    def show_description(self):
        """ Shows the description of the coctail """
        
        msg = f"Name:\n\t{self.name.title()}\nIngredients:"
        print(msg)

        """ Ingredients formated for output """
        [print(f"\t{x.title()}") for x in self.ingredients]
        
        msg = f"Glass:\n\t{self.glass.title()}\nGarnish:\n\t" \
            f"{self.garnish.title()}\nPrice:\n\t" \
            f"{self.price}€\nProcedure:\n\t{self.procedure}"
        print(msg)


cuba_libre = Drinks("cuba libre", "long drink", ["Rum", "Lemon juice",
                    "Coca-Cola"], "lemon slice", "Pick a long drink glass, " \
                    "fill it with ice and pour white rum (1oz), juice of half " \
                    "a lemon, and complete with coca-cola. Put a lemon slice " \
                    "as a garnish.", 14)

creme_abobora = Dishes("creme de abobora", "entradas", "Creme de abobora " \
                        "com suas sementes crocantes, óleo de caril e micro " \
                        "greens", ["abobora", "sementes de abobora", "óleo " \
                                    "de caril", "micro greens"], 8.50)