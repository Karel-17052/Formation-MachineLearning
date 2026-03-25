# -*- coding: utf-8 -*-
"""
Created on Sat Jul 26 11:06:44 2025

@author: karel
"""

import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import os
from IPython.display import display
print(os.getcwd())
data=pd.read_excel("C:\\Users\\karel\\OneDrive\\Bureau\\ISEP1\\AUTRES ISEP1\\ML\\titanic3.xlsx")
# panda est comme excel mais c'est beaucoup plus puissant beaucoup plus pratique 

data.shape

# (1309, 14) vérifier les dimensions du dataframe; comme dans numpy
# ici il a 1309 lignes et 14 colonnes 
pd.set_option('display.max_columns', None)  # Affiche toutes les colonnes
pd.set_option('display.width', None)        # Largeur illimitée
pd.set_option('display.max_colwidth', None) 
# paramètres de configurations de la sortie du tableau
data.columns
# pour voir les ent^tes de toutes ces colonnees 
display(data.head())
# qui donne par défaut les 5 premières lignes du data frame 

data=data.drop(['name','sibsp','parch','ticket','fare','cabin','embarked','boat','body','home.dest'],axis=1)
data=data.drop(['sibsp','parch','ticket','fare','cabin','embarked','boat','body','home.dest'],axis=1)

# on supprime certaines colonnes 
display(data.head())

data.describe()
# produit les statistiques de base pour chaque variable numérique
""" IMPORTANT: le count indique le nombre de ligne pour chaque variable 
on voit que la variable age a moins de lignes imputé pour les autres variables
donc cela signifie qu'il y a des données manquantes"""

data=data.fillna(data['age'].mean)
# 1ere option: on corrompte la dataset, on remplace les vameurs vides par la moyenne

data=data.dropna(axis=0)

# 2em option on élimine des lignes donc on travail sur l'axe 0
data.shape
data.describe()
"""une fois qu'on traite les données en supprimant les lignes avec des données manquantes, 
il faut se rappeler que ce n'est pluq sur toutes les lignes qu'on travaille"""

data['pclass'].value_counts()
# on veut savoir ceux qui sont en deuxieme classe ou troisieme 
data['pclass'].value_counts().plot.bar()
plt.show()
# on crée un diag en barre car panda fonctionne en collab avec matplotlib

data['age'].hist()
plt.show()

# data['age'].value_counts().plot.bar()
""" IMPORTANT de savoir le type de variable et le graphique adapté car ici, si on fait 
un hist sur les valeurs comptés, ça va ressemblre à un diag en barre. """

data.groupby(['pclass','sex']).mean()

data.groupby(['sex', 'pclass']).mean(numeric_only=True)
# IMPORTANT IMPORTANT IMPORTANT
# Il y avait une erreur car dans le dataset, la variable name y était mais elle n'est pas
# numérique donc on ne peut pas faire la moyenne, c'est pour ça que python me générait une erreur
# ça permet de faire des analyse par groupe 

""" pour les fonctions qui modifient le dataframe, le paramètre inplace permet de d'appliquer 
les résultats sur le dataframe"""

"""DATAFRAME et Série"""

# dans panda il ya deux structures de données: les séries et les dataframe
""" une série est une colonne dans un data frame. quand on met plusieurs séries
 ens, on a un dataframe    
Une série est un tableau NUMPY à une dimension à côté de laquelle on a ajouté une colonne 
d'index"""             
data['age']
 
""" la colonne d'index ne doit pas être confondu avec l'index du tableau numpy
on peut choisir d'indexé le tableau numpy avec les passagers du titanic"""
data=data.set_index('name')
data['age']
# il faut savoir qu'on ne peut assemblre les séries que si elles partagent le mm axe
# un dataframe est comme un dictionnaire qui contient des séries 
# Dict['clef']=valeur --- Df['colonne']=une série

# puisque serie est un TABLEAU NUMPY 1D, ON PEUT LUI APPLIQUER TOUTES LES MANIP D'UN TAB NUMPY
data['age'][0:10]
# sclicing
data['age']<18
# boolean indexing pour les passagers mineurs  maque boolean 
data[data['age']<18]
# [154 rows x 5 columns] on a donc 154 mineurs sur les données n'ayant pas de manquant 
data[data['age'] < 18]['pclass'].value_counts()
data[data['age']<18].groupby(['pclass','sex']).mean(numeric_only=True)

data['age'] #Série
data[['age','survived']]# dataframe

data.head()
data.columns
data.iloc[0,0]
data.iloc[0:2,0:2]
data.iloc[:,0:3:2]

# iloc= index localisation, cette fonction permet d'obtenir le mm résultat que si on 
# utilisait numpy exactement, les pas et tout 
data.loc[0:3, 'age']
# loc permet de sclicer mais en travaillant uniquement sur les colonnes
# petite diff, le premier et le dernier sont compris. C'est comme dans le language normal

data.loc[0:3, ['age','name']]
# pour plieurs colonnes, créer une liste de colonne en mettant les colonnes entre crochets

data[0:2]=data[0:2,:]
# mieux vaut faire la deuxième écriture et ne pas laisser de sous entendu 

# exo
data['age'][data['age']<=20]=0
data['age'][(20<data['age'])&(data['age']<=30)]=1
data['age'][(30<data['age'])&(data['age']<=40)]=2
data['age'][40<data['age']]=3
data['age'].value_counts()

# quand on fait l'opération une fois et qu'on la refais, bien sûr que ça va générer 
# une erreur car le fichier sur lequel on travail est déjà modifier en mémoire ram
# il faut à nouveau charger le fichier originale et recompiler 



