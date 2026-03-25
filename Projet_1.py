# -*- coding: utf-8 -*-
"""
Created on Mon Jul 21 19:10:32 2025

@author: karel
"""
classeur={'positif':[],'négatif':[]}
def trier(classeur,nombre):
    if nombre>=0:
        classeur['positif'].append(nombre) #ce faisant,on accède à la clé de la liste des positifs donc on peut utiliser la méthode append
    else:
        classeur['négatif'].append(nombre)
    print(classeur)
trier(classeur,-2)

def fibonnacci(n):
    A=[]
    a=0
    b=1
    while a<n:
        A.append(a)
        a,b=b,a+b
    print(A)
fibonnacci(4)       
