def zip_fct (a,b):
    return list(zip(a,b))

def filtered_product_fct(l):
    return list(filter(lambda p: p[1]>=30 ,l))

def affichage_fct(produits):
    for produit in produits:
        return(f"le produit {produit[0]} cout {produit[1]} DH")

def sort_fct(l):
    return(l.sort())

def to_tuple(l):
    return(tuple(l))

def moins_plus(l):
    moin_chere=min(l)
    plus_chere=max(l)
    return moin_chere ,plus_chere

def moins_chere(l):
    for elt in l :
        temp=l[0]  
        if elt<temp:
            temp=elt
    return temp
            
def plus_chere(l):
    for elt in l :
        temp=l[0]  
        if elt>temp:
            temp=elt
    return temp
            
def bonus(l):
    for elt in l :
        if elt[1]>1000:
            print(f"le produits {elt[0]} LUXE")
        else:
            print(f"le produits {elt[0]}")


        # luxe=list(map(lambda p: p>1000 ,l))
        # print(luxe)

