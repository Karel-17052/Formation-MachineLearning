# -*- coding: utf-8 -*-
"""
Created on Wed Jul 23 11:31:25 2025

@author: karel
"""

"""il existe deux méthodes pour créer des graphiques sur matplotlib:la plus simple est
 d'utiliser une fonction et l'autres est la programmation orientée objet"""
 
import matplotlib.pyplot as plt
import numpy as np
x=np.linspace(0,2,10)
y=x**2
print(x)
plt.plot(x,y)
plt.show()
# il faut que x et y aient les mm dimensions 
# courbe
plt.scatter(x,y)
plt.show()
"""paramètre de customization: couleur:c ,épaisseur:lw"""
plt.plot(x,y,label=,lw=,c=)

"""Le cycle de vie d'une figure"""

# pour commencer c'est pas souvent bon d'écrire plt.plot
plt.figure()
# la feuille de travail
plt.figure(figsize=(12,8))
plt.plot(x,y)
plt.show()
# utile quand on veut modifier les dimensions des axes. Les mesures sont en inch et non en cm
plt.figure(figsize=(12,8))
plt.plot(x,y)
plt.plot(x,x**3)
plt.title('figure1')
plt.xlabel('axe x')
plt.ylabel('axe y')
plt.show()
# nice
plt.figure(figsize=(10,5))
plt.plot(x,y,label='quadratique')
plt.plot(x,x**3,label='cubique')
plt.title('figure1')
plt.xlabel('axe x')
plt.ylabel('axe y')
plt.legend()
plt.show()
# pour la légende faut pas oublier de mettre les label dans la crétaion de la figure
plt.figure(figsize=(10,5))
plt.plot(x,y,label='quadratique')
plt.plot(x,x**3,label='cubique')
plt.title('figure1')
plt.xlabel('axe x')
plt.ylabel('axe y')
plt.legend()
plt.show()
plt.savefig('text.png')

# plt.subplot(lignes,colonnes,position)
# ligne et colonne; c le mnbre de ligne et colonne qu'on doit avoir sur notre grille
plt.figure(figsize=(5,5))
plt.subplot(2,1,1)
plt.plot(x,y,c='red',label='x et y')
plt.legend()
plt.xlabel('Axe x')
plt.ylabel('axe y')
plt.subplot(2,1,2)
plt.plot(x,np.sin(x),c='blue',label='sin(x)')
plt.legend()
plt.show()

""" cycle de vie de la figure matpltlib:
    -On crée une figure
    -on travail sur le premier grpahique
    -on fait le 2e graphique
    -on affiche le graphique """
# exo
dataset={f'expérience{i}':np.random.randn(100) for i in range(4)}
dataset
def graphique(data):
    n=len(data)
    plt.figure(figsize=(12,10))

    for k,i in zip(data.keys(), range(n)):
        plt.subplot(4,1,i+1)
        plt.plot(dataset[k],label=k)
        plt.title(k)
        plt.legend()
        
    plt.show()
graphique(dataset)    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    

















