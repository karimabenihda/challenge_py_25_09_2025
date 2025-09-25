
def zip_fct (a,b):
    return list(zip(a,b))

def filtered_product_fct(l):
    return list(filter(lambda p: p[1]>=30 ,l))

def affichage_fct(produits):
    for produit in produits:
        print(f"le produit {produit[0]} cout {produit[1]} DH")

def sort_fct(l):
    print(l.sort())

def to_tuple(l):
    print()
