'''#ex1
def Perimetre_rectangele(langueur,largeur):
    return (langueur*2+largeur*2)
def aire_rectangele(langueur,largeur):
    return langueur*largeur
def est_carre(langueur,largeur):
    return(largeur==langueur)
#pp
langueur=int(input("donner le langueur"))
largeur=int(input("donner le largeur"))
print(Perimetre_rectangele(langueur,largeur))
print(aire_rectangele(langueur,largeur))
print(est_carre(langueur,largeur))'''
'''#EX2
def saluer(nom,message="bonjour",ponctuation="!"):
    return f"{message},{nom},{ponctuation}"
#pp
nom=input("donner le nom")
print(saluer(nom))'''
#ex3
def somme_totale(*nombres):
    return sum(nombres)
print(somme_totale(2,3,4,5))
'''
def fiche_produit(**caract):
   for i in caract:
       print(i,caract[i])
def fiche_produit(**caract):
   for i in caract.items():
       print(i) 
fiche_produit(nom="Ordinateur",prix=799,stock=12) '''
#ex4
'''solde=100
def incrementer():
    solde=solde+50
    print("dans la fonction:",solde)
# incrementer()
print("en dehors:",solde)
def partie():
    score=0
    def appliquer_bonus():
        score=score+10
    appliquer_bonus()
    print("score final:",score)
partie()'''
#ex5
'''lists=[33,25,29,34,34,43,22]
resultat = map(lambda f:f*9/5+32, lists)
print(list(resultat))
res=(filter(lambda op: op >20, resultat))
print(list(res))'''
list=[("mariem",20),("maha",19),("ranim",23),("dorra",30)]
res=sorted(list, key=lambda c: c[1])
print(res)
#ex7
a=int(input("donner un nombre a"))
b=int(input("donner un nombre b"))
print(a*b)
