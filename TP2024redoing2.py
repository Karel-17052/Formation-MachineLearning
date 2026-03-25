# -*- coding: utf-8 -*-
"""
Created on Tue Aug  5 13:44:07 2025

@author: karel
"""
import pandas as pd
boissons=pd.read_csv("C:\\Users\\karel\\OneDrive\\Bureau\\ISEP1\\AUTRES ISEP1\\ML\\tppythonISEP\\boissons.csv")
boissons.columns
boissons.describe()
# Étape 4. Quel continent boit le plus de bière en moyenne ?
boissons.groupby(['continent']).mean(numeric_only=True)['beer_servings']
# EU    193.777778

# Étape 5. Pour chaque continent, affichez les statistiques de consommation de vin.
boissons.groupby(['continent']).agg({'wine_servings':['mean','min','max','std']})
"""
          wine_servings                    
                   mean min  max        std
continent                                  
AF            16.264151   0  233  38.846419
AS             9.068182   0  123  21.667034
EU           142.222222   0  370  97.421738
OC            35.625000   0  212  64.555790
SA            62.416667   1  221  88.620189
"""
# Étape 6. Affichez la consommation moyenne d'alcool par continent pour chaque colonne
boissons.groupby(['continent']).agg({'beer_servings':['mean'],'spirit_servings':['mean'],
                                     'wine_servings':['mean'],'total_litres_of_pure_alcohol':['mean']})
# Étape 7. Affichez la consommation d'alcool médiane par continent pour chaque colonne
boissons.groupby(['continent']).agg({'beer_servings':['median'],'spirit_servings':['median'],
                                     'wine_servings':['median'],'total_litres_of_pure_alcohol':['median']})
# Étape 8. Afficher les valeurs moyenne, minimale et maximale de la consommation d'alcool.
boissons['total_litres_of_pure_alcohol'].mean()
boissons['total_litres_of_pure_alcohol'].min()
boissons['total_litres_of_pure_alcohol'].max()

# =============================================================================
# B)	 Filtrage et tri des données
# =============================================================================

chipo=pd.read_csv("C:\\Users\\karel\\OneDrive\\Bureau\\ISEP1\\AUTRES ISEP1\\ML\\tppythonISEP\\chipo.csv")
chipo.columns
# Étape 5. Quel est le prix de chaque article ?
chipo[['item_name','item_price']]

# Étape 6. Trier par le nom de l'article
chipo.sort_values(by='item_name',ascending=True)

# Étape 7. Quelle était la quantité commandée de l'article le plus cher?
chipo.sort_values(by='item_name',ascending=True)['quantity']
# 2

# Étape 8. Combien de fois un bol de salade végétarienne a-t-il été commandé ? 
chipo[chipo['item_name']=='Veggie Salad Bowl']['quantity'].shape
# 18

# Étape 9Combien de fois quelqu'un a-t-il commandé plus d'un Canned Soda ?
caned=chipo[chipo['item_name']=='Canned Soda']
caned[1<caned['quantity']].shape
# 20

# =============================================================================
#  Calcul de quelques statistiques
# =============================================================================

baby_names=pd.read_csv("C:\\Users\\karel\\OneDrive\\Bureau\\ISEP1\\AUTRES ISEP1\\ML\\tppythonISEP\\name.csv")

# Étape 4. Voir les 10 premières entrées
baby_names.head(10)

#     Étape 5. Supprimez les colonnes Unnamed: 0: 0' et 'Id'
baby_names.columns
baby_names.drop(['Unnamed: 0', 'Id'],axis=1)

# Étape 6. Y a-t-il plus de noms masculins ou féminins dans l'ensemble de données ?
baby_names['Gender'].value_counts()
"""
F    558846
M    457549
"""
import numpy as np

unique, counts = np.unique(baby_names['Gender'], return_counts=True)
# Étape 7. Regroupez l'ensemble de données par nom et attribuez-lui des noms.
# Étape 8. Combien de noms différents existent dans l'ensemble de données ?
baby_names['Name'].value_counts().shape
# 17632

# Étape 9. Quel est le nom avec la plupart des occurrences ?
baby_names['Name'].mode()
# Riley

# Étape 10. Combien de noms différents ont le moins d'occurrences ? 
min_occ=baby_names['Name'].value_counts().min()
baby_names[baby_names['Name']==min_occ].shape
# 8

# Étape 11. Quelle est l'occurrence médiane de names?
baby_names['Name'].value_counts()[:,0].match(baby_names['Name'].value_counts().median())
baby_names['Name'].value_counts().median()
baby_names['Name'].value_counts().tail(50)

# =============================================================================
# C)	Visualisation
# =============================================================================
import matplotlib.pyplot as plt
import seaborn as sns

online_rt=pd.read_csv("C:\\Users\\karel\\OneDrive\\Bureau\\ISEP1\\AUTRES ISEP1\\ML\\tppythonISEP\\vente_detail.csv",encoding = 'latin1' )
online_rt = pd.read_csv(
    "C:\\Users\\karel\\OneDrive\\Bureau\\ISEP1\\AUTRES ISEP1\\ML\\tppythonISEP\\vente_detail.csv",
    sep=None,  # détection automatique du séparateur
    engine='python',  # moteur plus tolérant
    on_bad_lines='warn'  # affiche les warnings pour les lignes problématiques
)

# Étape 4. Créez un histogramme avec les 10 pays qui ont le plus de « Quantité » commandée, à l'exception du Royaume-Uni
online_rt.columns
saufUK=online_rt[online_rt['Country']!='United Kingdom']
plt.hist(saufUK.sort_values(by='Quantity',ascending=False).head(9)['Quantity'],saufUK['Country'])
plt.show()

plt.figure(figsize=(12, 8))
plt.bar(saufUK['Country'].head(9).index, saufUK.sort_values(by='Quantity',ascending=False).head(9)['Quantity']
        , color='skyblue', edgecolor='navy', alpha=0.7)
plt.title('Top 10 des pays par quantité commandée (hors Royaume-Uni)', fontsize=16, fontweight='bold')
plt.xlabel('Pays', fontsize=12)
plt.ylabel('Quantité totale commandée', fontsize=12)
plt.legend()
plt.show()

# Étape 5. Exclure les entrées de quantité négatives
online_rt_new=saufUK[saufUK['Quantity']>=0]

# Étape 6. Créez un nuage de points avec la quantité par unité de prix par CustomerID pour les 3 premiers pays (sauf le Royaume-Uni)
y=online_rt_new.sort_values(by='Quantity',ascending=False)['Quantity'].head(3)/online_rt_new.sort_values(by='Quantity',ascending=False)['UnitPrice'].head(3)
x=online_rt_new.sort_values(by='Quantity',ascending=False)['CustomerID'].head(3)
plt.scatter(x,y)
plt.show()

# Étape 7.1.1 Affichez les premières lignes de ce DataFrame.
online_rt_new.head(5)

# Étape 7.1.2 Affichez le type de UnitPrice
online_rt_new['UnitPrice'].dtype

# Étape 7.1.3 Extrayez les données de online_rt pour les ID client 12346.0 et 12347.0.
online_rt_new[online_rt_new['CustomerID']==12346.0]
online_rt_new[online_rt_new['CustomerID']== 12347.0]

# Étape 7.2.1 Découvrez les 3 premiers pays en termes de volume de ventes.
online_rt_new.sort_values(by='Quantity',ascending=False)['Country'].head(4)
online_rt_new.sort_values(by='Quantity',ascending=False).groupby(['Country']).head()
# Japan Netherlands EIRE

# =============================================================================
# ERREUR FATALE ERREUR FATALE ERREUR FATALE ERREUR FATALE
# =============================================================================

quantites_par_pays =online_rt_new.groupby('Country')['Quantity'].sum()
quantites_par_pays.sort_values(ascending=False).head()

# Étape 7.3.1 Ajoutez une colonne à online_rt appelée Revenue et calculez 
# les revenus (Quantity * UnitPrice) de chaque vente.
online_rt_new['Revenue']=online_rt_new['Quantity']*online_rt_new['UnitPrice']

# Étape 7.3.2 Regroupez par CustomerID et Country et découvrez le prix moyen (AvgPrice) que chaque client dépense par unité.
len(online_rt_new.groupby(['Country','CustomerID']))
AvgPrice=online_rt_new.groupby(['Country','CustomerID'])['Revenue'].sum()/online_rt_new.groupby(['Country'
                                    ,'CustomerID'])['Quantity'].sum()
online_rt_new['AvgPrice'] = (
    online_rt_new.groupby(['Country', 'CustomerID'])['Revenue'].transform('sum') /
    online_rt_new.groupby(['Country', 'CustomerID'])['Quantity'].transform('sum')
)
AvgPrice.shape
# Étape 7.3.3 Tracer
plt.subplot(1,3,1)
plt.scatter(online_rt_new[online_rt_new['Country']=='Germany']['Quantity'],online_rt_new[online_rt_new['Country']=='Germany']['AvgPrice'])
plt.xlabel()
plt.subplot(1,3,2)
plt.scatter(online_rt_new[online_rt_new['Country']=='Netherlands']['Quantity'],online_rt_new[online_rt_new['Country']=='Netherlands']['AvgPrice'])
plt.subplot(1,3,3)
plt.scatter(online_rt_new[online_rt_new['Country']=='EIRE']['Quantity'],online_rt_new[online_rt_new['Country']=='EIRE']['AvgPrice'])
plt.show()

# Étape 7.4.1 Tracer les données pour chaque CustomerID sur un seul graphique.
plt.scatter(online_rt_new['CustomerID'],online_rt_new['AvgPrice'])
plt.plot(online_rt_new['CustomerID'],online_rt_new['AvgPrice'])
plt.show()

for i in range(50):
    online_rt_new['UnitPrice'][(i<=online_rt_new['UnitPrice'])&(online_rt_new['UnitPrice']<i+1)]=i
online_rt_new['revenu2']=online_rt_new.groupby(['UnitPrice'])['Revenue'].transform('sum')

plt.plot( online_rt_new['UnitPrice'],online_rt_new['revenu2'])
plt.show()














