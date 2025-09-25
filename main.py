from lists import produits , prix
from fonctions import zip_fct,filtered_product_fct,affichage_fct,sort_fct
#1
onelist=zip_fct(produits , prix)
print(onelist)

#2
fitred=filtered_product_fct(onelist)
print("fitred",fitred)

# #3
afficher=affichage_fct(onelist)
print(afficher)

#4
sorted_product=sort_fct(prix)
print("sorted product",prix)