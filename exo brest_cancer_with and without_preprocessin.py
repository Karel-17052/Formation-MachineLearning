# -*- coding: utf-8 -*-
"""
Created on Mon Aug  4 16:15:32 2025

@author: karel
"""
import pandas as pd
dataset=pd.read_csv("C:\\Users\\karel\\OneDrive\\Bureau\\ISEP1\\AUTRES ISEP1\\ML\\Breast_cancer_dataset.csv")

dataset.columns
dataset=dataset[['diagnosis', 'radius_mean', 'texture_mean', 'perimeter_mean',
       'area_mean', 'smoothness_mean', 'compactness_mean', 'concavity_mean',
       'concave points_mean', 'symmetry_mean', 'fractal_dimension_mean',
       'radius_se', 'texture_se', 'perimeter_se', 'area_se', 'smoothness_se',
       'compactness_se', 'concavity_se', 'concave points_se', 'symmetry_se',
       'fractal_dimension_se', 'radius_worst', 'texture_worst',
       'perimeter_worst', 'area_worst', 'smoothness_worst',
       'compactness_worst', 'concavity_worst', 'concave points_worst',
       'symmetry_worst', 'fractal_dimension_worst']]
X=dataset.drop(['diagnosis'],axis=1)
y=dataset[['diagnosis']].replace(['B','M'],[0,1])

from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test=train_test_split(X,y, test_size=0.2)

# 2) entrainer et optimiser
from sklearn.model_selection import KFold
from sklearn.model_selection import GridSearchCV
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.preprocessing import PolynomialFeatures
import numpy as np

model=make_pipeline(PolynomialFeatures(),StandardScaler(),KNeighborsClassifier())
params={'polynomialfeatures__degree':[2,3,4],'n_neighbors':np.arange(1,25),'weights': ['uniform', 'distance'],
            'metric':['euclidean','manhattan']}
# tout à l'heure, il y avait erreur à cause de la façon dont on a nommé les clés du dico

# Voir les noms des étapes du pipeline
print(model.named_steps.keys())
# dict_keys(['polynomialfeatures', 'standardscaler', 'kneighborsclassifier'])

# Voir tous les paramètres disponibles
print(model.get_params().keys())


params = {
    'polynomialfeatures__degree': [2, 3, 4],
    'kneighborsclassifier__n_neighbors': np.arange(1, 25),
    'kneighborsclassifier__weights': ['uniform', 'distance'],
    'kneighborsclassifier__metric': ['euclidean', 'manhattan']
}

cv=KFold(5,shuffle=True,random_state=0)
grid=GridSearchCV(model, param_grid=params,cv=cv)
grid.fit(X_train,y_train)
grid.best_score_ #0.9736
grid.best_params_

# AVEC PRE PROCESSING

param_grid={'n_neighbors':np.arange(1,25),'weights': ['uniform', 'distance'],
            'metric':['euclidean','manhattan']}
grid=GridSearchCV(KNeighborsClassifier(),param_grid,cv=cv)
grid.fit(X_train,y_train)
grid.best_score_ #0.938
grid.best_params_

model=grid.best_estimator_
model.score(X_test, y_test)

import matplotlib.pyplot as plt 
from sklearn.metrics import confusion_matrix
confusion_matrix(y_test,model.predict(X_test))
import seaborn as sns
sns.heatmap(confusion_matrix(y_test,model.predict(X_test)), 
           annot=True,        # affiche les valeurs dans les cellules
           cmap='Blues',      # palette de couleurs
           fmt='d',           # format des nombres (entiers)
           cbar=True)         # barre de couleur
plt.show()

# 3) besoin de données supplémentaires
from sklearn.model_selection import learning_curve
N,train_score, val_score=learning_curve(model, X_train,y_train, train_sizes=np.linspace(0.2,1.0,10), cv=5)
plt.plot(N,train_score.mean(axis=1), label='train')
plt.plot(N, val_score.mean(axis=1), label='validation')
plt.xlabel('train_sizes')
plt.ylabel('scores')
plt.legend()
plt.show()

# Non on en a pas besoins
























