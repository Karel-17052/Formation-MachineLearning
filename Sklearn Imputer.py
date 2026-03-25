# -*- coding: utf-8 -*-
"""
Created on Thu Aug  7 11:17:21 2025

@author: karel
"""
import numpy as np
import matplotlib.pyplot as plt
from sklearn.pipeline import make_pipeline
from sklearn.pipeline import make_union

from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import SGDClassifier
import seaborn as sns
from sklearn.preprocessing import OneHotEncoder
from sklearn.impute import SimpleImputer

# il remplace toutes les valeurs manquantes par une valeur stat (moyenne, médiane, mode, constante)
X=np.array([[10,3],[0,4],[5,3],[np.nan,3]])
SimpleImputer(missing_values=np.nan)
# il faiut commencer par indiquer les valeurs manquantes(np.nan, +infin,nan...)
# on peut créer pluseires séries de simple u=imputer pour filtrer plusieurs types de variables
imputer=SimpleImputer(missing_values=np.nan,strategy='mean')
imputer.fit_transform(X)

X_test=np.array([[12,5],[40,2],[5,5],[np.nan,np.nan]])
imputer.transform(X_test)
# on voit que ça ne calcule pas la moyenne à nouveau. ca remplace tel quel dans l'autre data set 
# en revanche si on fità nouveua it will change

from sklearn.impute import KNNImputer
# il remplace toutes les valeurs manquantes par les valeurs des plus proches voisins
X=np.array([[10,3],[0,4],[5,6],[np.nan,7]])
imputer=KNNImputer(n_neighbors=1)
imputer.fit_transform(X)
 
from sklearn.impute import MissingIndicator
# variable booléen indiquant l'absence de données dans e datatset
X=np.array([[10,3],[0,np.nan],[5,6],[np.nan,7]])
MissingIndicator().fit_transform(X)

pipelin=make_union(SimpleImputer(strategy='constant',fill_value=-99),MissingIndicator())
pipelin.fit_transform(X)
# parfois le manque d'info est une info (projets stat); il peut être une info pour mieux faire le model

# APPLICATION
from sklearn.model_selection import GridSearchCV
import seaborn as sns
titanic=sns.load_dataset('titanic')
x=titanic[['pclass','age']]
y=titanic['survived']
from sklearn.model_selection import train_test_split
x_train, Xxtest, y_train, y_test=train_test_split(x,y, test_size=0.2)
model=make_pipeline(KNNImputer(),SGDClassifier())
params={'knnimputer__n_neighbors':[1,2,3,4]}
grid=GridSearchCV(model, param_grid=params,cv=5)
grid.fit(x_train,y_train)
grid.best_params_

# ON A PU OPTIMISER NOTRE PARAM DE KNNIMPUTER GRACE à GRIDSEAUCHCV 





