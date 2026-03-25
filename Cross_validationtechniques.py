# -*- coding: utf-8 -*-
"""
Created on Sun Aug  3 11:46:27 2025

@author: karel
"""
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
iris=load_iris()
X=iris.data
y=iris.target
print(X.shape)
plt.scatter(X[: ,0], X[:,1], c=y,alpha=0.8) 
plt.show()

from sklearn.model_selection import cross_val_score
from sklearn.model_selection import KFold
# mélanger le trainset, on découpe en k sections égales, les une après les autres. On train sur k-1
# on valide avec 1 et on alterne avec les autres possibilités
from sklearn.neighbors import KNeighborsClassifier
cv=KFold(5,shuffle=True,random_state=0)
# 5 c'est le plus courant, shuffle c'est pour activer le mélange du dataset
cross_val_score(KNeighborsClassifier(),X,y,cv=cv)

# Le leave one out est un technique extrême de kfold dans laquelle le nombre de split (lots) est égale au 
# nombre d'échantillon dans lr train set: On sort un seul echantillon, on train sur le reste et 
# on le valide sur ce seul échantillon et on sort un autre aisni de suite  jusqu'au dernier cadavre

# pour le faire on pourrait remplacer 5 dans cv par len(X)
# ou bien: 
from sklearn.model_selection import KFold, LeaveOneOut
cv=LeaveOneOut()
cross_val_score(KNeighborsClassifier(),X,y,cv=cv).mean() # pour voir le score
# le désavantage c'est quelle consomme énormément de puissance sur la machine
""" il y a un désavantage à utiliser kfold. Quand on a un dataset avec des classes déséquilibrées
quand le suffle sera fait, on risque de se retrouver avec des split(lots) dans lesquels certaines
classes n'apparaissent pas
Elle est utile dans les cas de régression où il n'y a pas de classe"""

# Alternative au KFold: Shufflesplit
# elle consiste à prendre le dataset et à définir une portion de donnée pour la validation et une
# autre pour l'entrainement. Puis on va regrouper à nouveau les données, on va remélanger et on 
# va recommencer autant de fois qu'on désire avec à chaque fois la mm proportion

from sklearn.model_selection import KFold, ShuffleSplit
cv=ShuffleSplit(4,test_size=0.2)
cross_val_score(KNeighborsClassifier(),X,y,cv=cv) 
# ça nous donne 4 score car on a fait quatre fois l'opération, mélanger découpé
"""Quand on a des classes déséquilibrées c'est désabvanageux"""

# CLASSE DESEQUILIBRE-->STRATIFIED KFOLD; MARCHE TOUT LE TEMPS

""" C'est le choix par défaur; c'est une technique assez sûr qui fonctionne en général très bien
ça consiste à créer des splits dans lesquels on aura à chaque instant une petite portion de chacune
 de nos classes
Pour ce faire, la machine crée des strata=classes; elle trie les donné du data set selon les classes
Puis elle demande combien de crossvalid ou de split on désire avoir dans les différentes 
classes. Soit n ce nombre
Elle découpe chaque classe dans des portions presque toutes égales à n et après elle mélange un à 
un"""

from sklearn.model_selection import KFold, StratifiedKFold
cv=StratifiedKFold(4)
cross_val_score(KNeighborsClassifier(),X,y,cv=cv)

# GROUP KFOLD dans le cas de VARIABLES DEPENDANTES
# il est important de faire la cross validation en considérant certains groupes qui représentent
# un facteur d'influence dans le dataset
""" par exemple pour le jeu de carte, on peut regouper suivant le motif coeur trefle...
puis on divise chaque groupe en mm nbre de split(lot=entrainement) pourensuite les rassembler pour créer
nos différents packets de cross validation. On prend un de chaque groupe qui constitue
le validation set; puis on entraine sur touts les autres. on stratifie le validation set, on encrée un autre 
et on refait la mm ops pour couvrir tout"""

from sklearn.model_selection import KFold, GroupKFold
cv=GroupKFold(5).get_n_splits(X,y,groups=X[:,0])
cross_val_score(KNeighborsClassifier(),X,y,cv=cv) 






















































 































































