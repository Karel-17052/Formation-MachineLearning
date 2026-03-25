# -*- coding: utf-8 -*-
"""
Created on Fri Aug  1 18:18:36 2025

@author: karel
"""
# le ml consiste à développer un modèle mathématique à partir de données explicite
# c'est donner à la machine la capacité d'apprendre sans la programmer de façon explicite
# Arthur Samuel

""" Dans l'apprentissage supervisé, la machine reçoit des données caractérisées par des varaibles
x annotés d'une variable y. Les variables x sont les features(caractéristique) et y label (étiquette)
Le but est que la machine prédise y à partir des features
Après on spécifie le type de modèle que la machine doit apprendre(linéaire, polynomiale,
                                                                  réseau de neurone...)
Puis on spécifie les hyper paramètres du modèle 
Après cela, la machine commence à cox. Elle utilise un algo d'optimisation pour trouvers les 
paramètres qui donnent les meilleurs performances pour les données du dataset: c'est la phase 
d'entrainement. Une fois que c'est fini, le modèle est prêt. Une fois qu'on lui donne une feature, 
elle va utiliser le modèle pour prédire la target"""

# LES ETAPES
# Sélectionner un estimateur et préciser ses hyperparamètres: model=linearregression(..)
# entrainer le modèle sur les données X,y divisé en deux tableaux nump :model.fit(X,y)
# Ne pas oublier le y.reshape(shape[0],1) pour le y
# Evaluer le modèle: model.score(X,y): on fait passer à nouveau les données X dans le modèle pour 
# voir les prédictions de la machine par rapport aux valeurs y
# Utiliser le modèle: model.predict() si on est satisfait des performances du modèle
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
model=LinearRegression()

np.random.seed(0)
m=100 #créer 100 sample(ligne de jeu de donnée)
X=np.linspace(0, 10,m).reshape((m,1))
# bien préciser les dimensions
y=X+np.random.randn(m,1)
plt.scatter(X,y)
plt.show()
# X et y
from sklearn.linear_model import LinearRegression
model=LinearRegression()
model.fit(X,y)
model.score(X,y)
prediction=model.predict(X)

plt.scatter(X,y)
plt.plot(X,prediction)
plt.show()
# C'est fait
y=X**2+np.random.randn(m,1)
from sklearn.linear_model import LinearRegression
model=LinearRegression()
model.fit(X,y)
model.score(X,y)
prediction=model.predict(X)

plt.scatter(X,y)
plt.plot(X,prediction)
plt.show()
# on voit que le modèle ne rentre pas bien dans les données 
from sklearn.linear_model import LinearRegression
from sklearn.svm import SVR
model=SVR(C=100)
model.fit(X,y)
model.score(X,y)
prediction=model.predict(X)
plt.scatter(X,y)
plt.plot(X,prediction,c='r')
plt.show()


                                """CLASSIFICATION"""
import seaborn as sns
import pandas as pd
titanic=sns.load_dataset('titanic')
titanic.columns
titanic=titanic[['survived','pclass','sex','age']]
titanic.dropna(axis=0, inplace=True)
titanic['sex'].replace(['male','female'],[0,1],inplace=True)
# car pour faire du ML il faut de valeurs numérique; on ne peut faire des calculs avec des mots
titanic.head()

from sklearn.neighbors import KNeighborsClassifier
model=KNeighborsClassifier(1)
# on charge un modèle de classification
y=titanic.iloc[:,0]
X=titanic.iloc[:,1:]
""" y=titanic['survived']
X=titanic.drop(['survived'],axis=1)"""
model.fit(X,y)
model.score(X,y)
prediction=model.predict(X)
plt.scatter(X,y)
# on l'netraine, on évalue la performance et on prédit
def survie (model,pclass,sex,age):
    X=np.array([pclass,sex,age]).reshape((1,3))
    # important sur le reshape
    print(model.predict(X))
survie(model,1,0,15)

def survie (model,pclass,sex,age):
    X=np.array([pclass,sex,age]).reshape((1,3))
    # important sur le reshape
    print(model.predict(X))
    print(model.predict_proba(X))
# calculer la probabilité d'appartenir à la classe 0(mort) ou à la claase 1 (vie)
survie(model,1,0,15)

# exo
A=np.zeros((1,10))
from sklearn.neighbors import KNeighborsClassifier
for i in range(1,11):
    model=KNeighborsClassifier(i)
    # on charge un modèle de classification
    y=titanic.iloc[:,0]
    X=titanic.iloc[:,1:]
    """ y=titanic['survived']
    X=titanic.drop(['survived'],axis=1)"""
    model.fit(X,y)
    S=model.score(X,y)
    A[0,i-1]=S
T=A.argsort()
T





