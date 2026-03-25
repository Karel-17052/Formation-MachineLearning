# -*- coding: utf-8 -*-
"""
Created on Sun Jul 20 22:17:39 2025

@author: karel
"""
# =============================================================================
# Variables et fonction
# =============================================================================
x=3
y=4
print(x==y)
# la ligne retourne une variable booléenne. On a pas besoin de dire if... return false. 
# elle mermet la comparaison
print(False & True)
x=3
y=3
x,y=3
# all of this is the same
f=lambda x:x**2
print(f(3))
# définir une fonction de type mathématique
f=lambda x,y:x**2+y

def e_potentielle(m,g,h):
    E=m*g*h
    print("L'ep est ", E,'Joule')
print(e_potentielle(m=1, g=9.8, h=1))

def e_potentielle(m,g,h):
    E=m*g*h
    print("L'ep est ", E,'Joule')
    return E
# le return permet à la fonction de produire un résultat. Je peux l'utiliser dans la suite alors que 
# préalablement, on ne pouvait le faire. 
print(e_potentielle(1, 9.8, 1))

"""Si on veut, on peut affecter une valeur à g ppar ex 9,81 puisqu'on est sur terre
Une fois sur Mars, on modifie à l'intérieur"""
def e_potentielle(m,h=1,g=9.81): #mais il faut que l'affectation soit en dernier argument
    E=m*g*h
    print("L'ep est", E,'Joule')
print(e_potentielle(m=1, g=9, h=2))

# exo
def e_potentielle(m,e_limite,g,h):
    E=m*g*h
    return E<e_limite
e_potentielle(m=1,e_limite=4,g=9, h=1)

for i in range(10):
    """ range est une fonction qui génère une séquence de nombre terminant par n-1
    Il prend en réalité 3 arguments: le départ, l'arrivée-1, le bond"""
for i in range(3,10,2):
    print(i)
# on a donc une séquence qui commence par 3 et qui avance par bon de 2 et ne peut depasser 9
# on peut aussi faire sortir ka séquence en compatnt du plus grand au plus petit
for i in range(10,0,-1):
    print(e_potentielle(i,i,i))
x=0
while x<10:
    x+=1
    print(x)
# exo fibonnaci
def fibonnacci(n):
    if n>=2:
        result=fibonnacci(n-1)+fibonnacci(n-2)
    else:
        result=1
    return result

def suite(n):
    for i in range(n):
         print(fibonnacci(i))
suite(4)

def suite(n):
    for i in range(n):
        return fibonnacci(i)
suite(4) """1 car return renvoie la première valeur qu'il rencontre et conserve ca 
c'est puorquoi ça ne sort pas le autres valkeurs alors que pour celui d'enbas avec le print, ça 
print à chque étape"""

def suite(n):
    for i in range(n):
         print(fibonnacci(i))
suite(4)

def fibonnacci(n):
    for i in range(n):
        if i>=2:
            result=fibonnacci(i-1)+fibonnacci(i-2)
        else:
            result=1
        print(result)
fibonnacci(4)











