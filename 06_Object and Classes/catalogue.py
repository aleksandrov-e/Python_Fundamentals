class Catalogue:
    __products = []
    def __init__(self,name):
        self.name = name
    def add_product(self,product):
        Catalogue.__products.append(product)
    def get_by_letter(self,letter):
        products = []
        for product in Catalogue.__products:
            if product.startswith(letter):
              products.append(product)
        return products
    def __repr__(self):
        result = ""
        result += f"Items in the {self.name} catalogue:"
        for product in sorted(Catalogue.__products):
            result += f"\n{product}"
        return result

catalogue = Catalogue("Furniture")
catalogue.add_product("Sofa")
catalogue.add_product("Mirror")
catalogue.add_product("Desk")
catalogue.add_product("Chair")
catalogue.add_product("Carpet")
print(catalogue.get_by_letter("C"))
print(catalogue)
