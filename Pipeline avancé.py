# -*- coding: utf-8 -*-
"""
Created on Mon Aug  4 21:54:07 2025

@author: karel
"""
import numpy as np
import matplotlib.pyplot as plt
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import SGDClassifier
import seaborn as sns
from sklearn.preprocessing import OneHotEncoder
from sklearn.impute import SimpleImputer

titanic=sns.load_dataset('titanic')
titanic.head()
y=titanic['survived']
X=titanic.drop('survived',axis=1)
Z=titanic['survived']+titanic['pclass']

# si on désire utiliser un transformer sur le dataset, il va falloir faire le tri dans nos différentes
# colonnes car le StandardScaler ne prend que des valeurs numériques; donc quand on lui donne des colonnes
# comme sexe, ou autre il retourne une erreur
""" quand on construit une pipeline avec à son bout un estimateur, on a envie de faire passer le datase
en entier afin d'utiliser toutes les colonnes pour entrainer l'estimateur. Lepb ici est que
Standarsclarer ne peut le faire car il ya des string dedans. Il faut donc chercher un mécanisme
qui utilise certians transformer pour certaines variables"""

from sklearn.compose import make_column_transformer
transformer=make_column_transformer((StandardScaler(),['age','fare']))
"""cela permet de créer un transformer qui ne va appliquer une fonction de transformation que sur 
certaines colonnes, les colonnes que l'on indique"""
transformer.fit_transform(X)

# A présent, au lieu d'utiliser ce transformer telquel, on va le use dans la pipeline
model=make_pipeline(transformer,SGDClassifier())

""" Ce qu'on fait souvent pour avoir une pipeline plus riche, plus complexe, c'est de faire le tri entre les 
colonnes qui sont des variables catégorielles et les colonnes qui sont des variables numériques"""
numerical_features=['pclass','age','fare']
categorial_features=['sex','deck','alone']
# chercher une fonction qui permet de faire ça
# make_column_transformer((....,numerical_features),(....,categorial_features))
# Cette série de tranformation en pointillée, il va falloir l'écrire sous forme de pipelin'
numerical_pipeline=make_pipeline(SimpleImputer(),StandardScaler())
categorial_pipeline=make_pipeline(SimpleImputer(strategy='most_frequent'),OneHotEncoder())

preprocessor=make_column_transformer((numerical_pipeline,numerical_features),
                        (categorial_pipeline,categorial_features))
# ci dessus un tranformer
model=make_pipeline(preprocessor,SGDClassifier())
model.fit(X,y)

# la fonction make_column_selectors
""" elle permet de sélectionner les variables non pas de façon explicite mais selon le type """
from sklearn.compose import make_column_selector
numerical_features=make_column_selector(dtype_include=np.number())
categorial_features=make_column_selector(dtype_exclude=np.number())
# on sélectionne d'abord tout ce qui est numérique, puis tout ce qui ne l'est pas
from sklearn.compose import make_column_selector
numerical_features=make_column_selector(dtype_include=np.number())
categorial_features=make_column_selector(dtype_exclude=np.number())

# Makeunion: crée des colonnes ou ens de colonne côte à côte suivant chacune des instruction donnnées
from sklearn.pipeline import make_union

numerical_Union=make_union(SimpleImputer(),StandardScaler())

# CRER UN PIPELINE SUR TOUT LE DATASET

# TRANSFORMER
num=make_column_selector(dtype_include='number')
cat=make_column_selector(dtype_exclude='number')

trans_num=make_pipeline(SimpleImputer(),StandardScaler())
trans_cat=make_pipeline(SimpleImputer(strategy='most_frequent'),OneHotEncoder(),StandardScaler())
transformer=make_column_transformer((trans_num,num),(trans_cat,cat)) 

# PIPELINE
model=make_pipeline(transformer,SGDClassifier())
model.fit(X_train,y_train)





































































