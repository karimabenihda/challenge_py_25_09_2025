from lists import produits , prix
from fonctions import zip_fct,filtered_product_fct,affichage_fct,sort_fct,to_tuple,moins_plus,moins_chere,plus_chere,bonus,menu,afficher,ajouter
#1
onelist=zip_fct(produits , prix)
print(onelist)

#2
# fitred=filtered_product_fct(onelist)
# print("fitred",fitred)

# # #3
# afficher=affichage_fct(onelist)
# print(afficher)

# #4 #5
# sorted_product=sort_fct(prix)
# print("sorted product",prix)

# #6
# tuples=to_tuple(prix)
# print("tuples",tuples)

# #7
# statistics=moins_plus(onelist)
# print("moins plus: ",statistics)

# moins_chere=moins_chere(prix)
# print("moins: ",moins_chere)

# plus_chere=plus_chere(prix)
# print("moins: ",plus_chere)

# #8
# bonus(onelist)

afficher(onelist)


