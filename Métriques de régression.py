# -*- coding: utf-8 -*-
"""
Created on Sun Aug  3 18:34:18 2025

@author: karel
"""
import numpy as np
import matplotlib.pyplot as plt
from sklearn.metrics import *
# on a importé tout le contenu du module metrics
y=np.array([1])
y_pred=np.array([3])
print('MAE:', mean_absolute_error(y,y_pred))
print('MSE:', mean_squared_error(y,y_pred))

y=np.array([1,2])
y_pred=np.array([5,2])
print('MAE:', mean_absolute_error(y,y_pred))
print('RMSE:', np.sqrt(mean_squared_error(y,y_pred)))
# la RMSE pénalise plus les grandes erreurs que la MAE
""" considérons une voiture avec un système de freinage. On développe deux modèles pour estimer 
la distance de freinage. Le modèle A fait une erreur de 10m et une autre de 0
Si on évalue ce modèle avec la MAE, il obtien une erreur de 5m
Le modèle B quant à lui effectue une erreur de 6m, et une autre de 5m ce qui lui vaut une moyenne de
5.5m C'est donc le modèle A qui l'emporte. Mais est ce une bonne chose? 
A a tout de mm fait une erreurde 10m qui est très grave; sur une telle disatnce, une voiture a la possi
bilité de faire un accident ou d'écraser un piéton.
en évaluant avec la MSE:
le modèle A obtient une erreur de 7m (racine de 10^2+0^2 le tout sur 2) et le B une erreur de 5.52
C'est donc le B qui l'emporte dans cette situation
Ce qui explique ça, c'est que la MSE pénalise beaucoup plus les grandes erreurs que la MAE
EN effet, faire une errreur de 10m ce n'est pas juste 10 foisplus grave que faire une erreur de 1m
mais ça devient 100 fois plus grave puisque e carré de 10=100'"""

# MSE --> GRANDE IMPORTANCE AUX GRANDES ERREURS
# cela peut être crucial dans les hyper paramètres d'un model

# Si les grandes erreurs sont provoquées par les valeurs abbérantes il vaut mieux se tourner vers
# la MAE

"""Il existe une autre métrique qui est moins sensible aux valeurs abbérantes: la médiane absolute 
error, elle retourne la médianne de toutes nos erreurs"""
y=np.array([1,2,2,3,5,2])
y_pred=np.array([5,2,2,5,7,1000])
print('MAE:', mean_absolute_error(y,y_pred))
print('RMSE:', np.sqrt(mean_squared_error(y,y_pred)))
# On a de très grosse erreur en considérant MAE et RMSE et on dirait que le modèle effectue de grosses*
# erreurs alors que la réalité est différente; il effectue une seule grande erreur
print('Median AE:', median_absolute_error(y,y_pred))
# mais ce ne serait pas très cool de dire aux gens que le modèle fait une erreur de 2$ alors qu'il 
# peut faire perdre des centaines de $

# QUE FAIRE
# Tout utiliser ainsi on récolte plus d'info
import pandas as pd
boston=pd.read_csv("C:\\Users\\karel\\OneDrive\\Bureau\\ISEP1\\AUTRES ISEP1\\ML\\HousingData.csv")
boston.columns

# from sklearn.datasets import fetch_california_housing  # Alternative
# california=fetch_california_housing()
boston=boston.dropna(axis=0)
from sklearn.linear_model import LinearRegression
X=boston.iloc[:,1:]
y=boston.iloc[:,0]
model=LinearRegression()
model.fit(X,y)
model.score(X, y)
y_pred=model.predict(X)
print(X.shape[1])
for i in range(X.shape[1]):
    
    plt.scatter(X.iloc[:,i],y,label='y')
    plt.scatter(X.iloc[:,i],y_pred,label='y_pred', alpha=0.8)
    plt.legend()
    plt.show()

# une fois que c'est comme ça, on ne va pas juste calculer les erreurs pour évaluer la perfomance
# on peut voir la distribution, les quintiles etc

err_hist=np.abs(y-y_pred)
plt.hist(err_hist,bins=50)
plt.show()
# sur cet histogramme, on peut constater que nos erreurs suivent une loi de distribution exponentielle
# la quasi totalité du temps c'est comme ça

# GROSSOMODO: NE PAS SE LIMITER à UNE SEULE METRIQUE

"""R^2"""
""" il évalue la performance du modèle par rapport au niveau de variation présent dans les données
Il représente le nombre que sort la fonction score()
Ici, le modèle décrit 44% des variations du prix de l'imobillier'
"""
from sklearn.model_selection import cross_val_score
cv=StratifiedKFold(4)
cross_val_score(LinearRegression(),X,y,cv=3,scoring='neg_mean_squared_error')
# pour utiliser ces métriques dans une crossvalidation, il nous faut écrire pour l'argument scoring
# une chaine de caractère contenant les différentes métriques 

# si on oublie, on écrti ce qu'on veut et il nous donne les bonnes choses






































