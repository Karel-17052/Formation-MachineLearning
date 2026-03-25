# -*- coding: utf-8 -*-
"""
Created on Thu Aug  7 11:58:34 2025

@author: karel
"""

# quand on forunit au model des varibales qui ne sont pas utiles, cela affecte sa performance de façon
# négative

# VARIANCETHRESHOLD
# élimine les variables dont la variance est inférieure à un certains seuil; il ne sert à rien d'avoir des variables qui ne varient pas 

import numpy as np
import matplotlib.pyplot as plt
from sklearn.feature_selection import VarianceThreshold
from sklearn.datasets import load_iris
from sklearn.linear_model import SGDClassifier

iris=load_iris()
x=iris.data
y=iris.target
plt.plot(x)
plt.legend(iris.feature_names)
plt.show()
x.shape
x.var(axis=0)
# variance suivant les colonnes 
selector=VarianceThreshold(threshold=0.2)
selector.fit_transform(x)
# la colonne sepalwitdh a été supprimé mais le nom des var n'apparais pas 
selector.get_support()
# tab boléen qui prend true si c maintenu 
np.array(iris.feature_names)[selector.get_support()]

# SelectKBest

from sklearn.feature_selection import SelectKBest,chi2
chi2(x,y)

# il retourne deux tableaux humpy. Le premier contenant le score du test de chi2. Plus il est éléve, 
# plus il y a une dépendance ente la var X et y 
selector=SelectKBest(chi2,k=1)
selector.fit_transform(x,y)
# il faut faire passer x et y car pour faire le test de chi2 il a besoin de x et  y 
#chi2 k=1: la valeur du score de chi2 la plus élevée
selector.get_support()
np.array(iris.feature_names)[selector.get_support()]

selector=SelectKBest(chi2,k=2)
selector.fit_transform(x,y)
np.array(iris.feature_names)[selector.get_support()]

# selectpercentil: sélectionne suivant un pourcentage de dépendance

# SELECT FROM MODEL
""" pré entrainer un estimateur sur tout le data set et examiner ses coeffficients pour voir 
quelles sont les variables importantes; on déduit l'importance des variables en analysant les 
coefficients associés"""

# Pour ce faire, il faut faire appel à un estimateur qui developpe des coefs
from sklearn.feature_selection import SelectFromModel
selector=SelectFromModel(SGDClassifier(random_state=0),threshold='mean')
selector.fit_transform(x,y)
selector.get_support()
# sup à la moyenne des coef
selector.estimator_.coef_

# RFE RFECV
""" on entraine l'estrimateur, on élimine des variables, on réinjecte les variables dans l'estimateurs,
etc... jusqu'à avoir un nombre de variables qui nous satisfait"""
from sklearn.feature_selection import RFE, RFECV
selector=RFECV(SGDClassifier(random_state=0),step=1,min_features_to_select=2,cv=5)
selector.fit_transform(x,y)
selector.ranking_
# les rangs. Du premier au plus petit
# step: nbre à éliminer a chaque tour
# min_features_to_select: combien de var on veut avoir à la fin de notre algo récursif
selector.cv_results_
# on remarque que pour le mean_test_score, le deuxième est sup au premier, càd suite à la suppression
# d'une vari; ensuite il supp une autre et il voit que le coef diminue donc il vaut meiux ne pas 
# sup. C'est pour ça on  a un min de 3 et non 2 '





















