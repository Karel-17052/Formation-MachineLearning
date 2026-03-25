# -*- coding: utf-8 -*-
"""
Created on Sat Jul 26 18:10:14 2025

@author: karel
"""

                """Bitcoins and timeseries"""
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd 
bitcoin=pd.read_csv("C:\\Users\\karel\\OneDrive\\Bureau\\ISEP1\\AUTRES ISEP1\\ML\\daily_AAPL.csv")
bitcoin.head()
bitcoin['close'].plot(figsize=(9,6))
plt.show()

""" mais on aimerais avoir le temps en abscisse, ceci du dait qu'on a pas indiqué  à panda
qu'on aimerait avoir des données temporelles"""
bitcoin.index
#par défaut, on a ce index :RangeIndex(start=0, stop=3019, step=1)
# celui ci est par défaut sur notre tableau et pa défait sur notre graphique matplotlib
# c'est le système d'index d'une série qui est différent des index du NDarray
# pour ce corriger, on ajoute un nouveau paramètre comme suit:

bitcoin=pd.read_csv("C:\\Users\\karel\\OneDrive\\Bureau\\ISEP1\\AUTRES ISEP1\\ML\\daily_AAPL.csv",index_col='timestamp')
bitcoin.head()
# ce qui a pour effet de remplacer la colonne d'index du dataframe par les dates
bitcoin['close'].plot(figsize=(9,6))
plt.show()
# changement aussi sur le graphique 
"""il faut maintenir dire à panda qiue cette colonne d'index doit être interprété comme étant une date""" 

bitcoin=pd.read_csv("C:\\Users\\karel\\OneDrive\\Bureau\\ISEP1\\AUTRES ISEP1\\ML\\GOOGL_2006-01-01_to_2018-01-01.csv",index_col='Date', parse_dates=True)
bitcoin.head()
bitcoin.index
# On obtient maintenant un iindex du type DatetimeIndex.On peut commencer l'analyse de le série temporelle 
bitcoin['close'].plot(figsize=(9,6))
plt.show()

""" On pourra faire de l'indexing et du slicing sur des dates"""
bitcoin_2016 = bitcoin.loc[bitcoin.index.year == 2016]
bitcoin_2016['close'].plot()
plt.show()
# l'évolution en 2016

bitcoin = bitcoin.sort_index()
bitcoin['2008':'2016']['close'].plot()
plt.show()
"""KeyError: 'Value based partial slicing on non-monotonic DatetimeIndexes 
with non-existing keys is not allowed.'"""
# quand on a l'erreur ci dessus, trier les index comme ci dessus
# entre 2008 et 2016

june_2016 = bitcoin.loc[(bitcoin.index.year == 2016) & (bitcoin.index.month == 6)]
june_2016['close'].plot()
plt.show()

# pour un mois donnné
bitcoin.loc['2014':'2017','close'].plot()
plt.show()

"""Panda s'adapte au format de date, il ne faut pas s'inquiéter"""
pd.to_datetime('2019/03/20')
# si panda n'arrive pas nous mme on peut le faire avce cette fonction ci 

# resample permet de regrouper nos données selon une fréquence temporelle avec des fonction

Fonction resample
# elle permet de regrouper les données selon une fréquence temporelle 
bitcoin_2016 = bitcoin.loc[bitcoin.index.year == 2016]
bitcoin_2016['close'].resample('M').mean().plot()
plt.show()
# l'évolution du bitcoin en 2016 en faisant la moyenne siur chaque mois
bitcoin_2016['close'].resample('W').mean().plot()
plt.show()
# l'évolution du bitcoin en 2016 en faisant la moyenne siur chaque semaine
bitcoin_2016['close'].resample('2W').mean().plot()
plt.show()
# l'évolution du bitcoin en 2016 en faisant la moyenne siur chaque 2 semaine
bitcoin_2016['close'].resample('w').std().plot()
plt.show()
# permet de voir à quel point le bitcoin était volatile en 2016
# on remarque qu'il était volatile sur toute la période

plt.figure(figsize=(12,8))
bitcoin_2016['close'].plot()
bitcoin_2016['close'].resample('M').mean().plot(label='moyenne par mois',lw=3,ls=':')
bitcoin_2016['close'].resample('W').mean().plot(label='moyenne par semaine',lw=2,ls='--')
plt.legend()
plt.show()
# on affiche tout ca sur un mm graphique

plt.figure(figsize=(12,8))
plt.subplot(2,1,1)
bitcoin_2016['close'].plot()
plt.subplot(2,1,2)
bitcoin_2016['close'].resample('M').mean().plot(label='moyenne par mois',lw=3,ls=':')
plt.legend()
plt.show()
# alternative avec subplot

bitcoin_2016['close'].resample('W').agg(['mean','std','min','max'])
# on obtient un tableau avec les stat prévues en haut 
m=bitcoin['close'].resample('W').agg(['mean','std','min','max'])
plt.figure(figsize=(12,8))
m['mean']['2016'].plot(label='moyenne par semaine')
plt.fill_between(m.index,m['max'],m['min'],alpha=0.2,label='min-max par semaine')
plt.legend()
plt.show()

"""Moving average moyenne mobile"""

bitcoin_2016['close'].rolling(window=7).mean().plot()
plt.show()
# moyenne mobile d'ordre 7
plt.figure(figsize=(12,8))
bitcoin_2016['close'].plot()
bitcoin_2016['close'].resample('M').mean().plot(label='moyenne par mois',lw=3,ls=':')
bitcoin_2016['close'].resample('W').mean().plot(label='moyenne par semaine',lw=2,ls='--')
bitcoin_2016['close'].rolling(window=7).mean().plot(label='moyenne mobile d7',lw=2)

plt.legend()
plt.show()
# tout sur un mm graphique 
june_2016['close'].plot()
june_2016['close'].rolling(window=7).mean().plot()
plt.show()
# on constate que la mm ne se calcule pas pour quelque valeurs 
june_2016['close'].plot()
june_2016['close'].rolling(window=7).mean().plot()
june_2016['close'].rolling(window=7,center=True).mean().plot()
plt.show()
# ici ca va un peu moieux, mais il y a tjrs des manquants 
"""pour régler ce problème, on va faire un lissage exponantiel simple avec la formule 
de L1"""
june_2016['close'].plot()
for i in np.arange(0.1,1,0.2):
    june_2016['close'].ewm(alpha=i).mean().plot(label=f'lis expo sple alpha={i}',ls=':')
june_2016['close'].rolling(window=7,center=True).mean().plot(label='moyenne mob centrée')
plt.legend()
plt.show()

# ewm:exponentiel weightet fonction

                                """ASSEMBLER DES DATA SETS"""
# avec numpy auqnd on a deux tableau pas de mm dim et on utilise concatenate dessus ça marche pas 
# mais avec panda pas de pb

ether=pd.read_csv("C:\\Users\\karel\\OneDrive\\Bureau\\ISEP1\\AUTRES ISEP1\\ML\\archive (2)\\IBM_2006-01-01_to_2018-01-01.csv")
ether.head()

ether=pd.read_csv("C:\\Users\\karel\\OneDrive\\Bureau\\ISEP1\\AUTRES ISEP1\\ML\\archive (2)\\IBM_2006-01-01_to_2018-01-01.csv",index_col='Date', parse_dates=True)
ether.loc[(ether.index.year == 2016)]['Close'].plot()
plt.show()
# on voit

pd.merge(bitcoin, ether, on='Date', how='inner')
# retourne un tableau inner signifie que on prend l'intersection. Cad si btc compence à l'anné 2015 et eth  2011,
 # ca commence mtn en 2015  on refait le mm processus pour la fin 

btc_eth=pd.merge(bitcoin, ether, on='Date', how='inner', suffixes=('_btc','_eth'))
# nommer les x et y 
btc_eth[['Close_btc','Close_eth']].plot(figsize=(12,8))
plt.show()
# mais on remarque que les deux cryptommonaies ne partagent pas la mm échelle
# pour rgler ça l'astuce est de faire des subplot
btc_eth[['Close_btc','Close_eth']].plot(subplots=True, figsize=(12,8))
plt.show()
# on obtient aisni deux graphqieus sur une mm figure 

""" on se demande la corrélation entre ces deux cryptomonnaies"""
btc_eth[['Close_btc','Close_eth']].corr()
# on obtient une matrice de corrélation un peu comme sur numpy ou mpllib

""" EXO: TRADING STRATEGY"""
bitcoin['Buy']=np.zeros((len(bitcoin)))
bitcoin['Sell']=np.zeros((len(bitcoin)))

bitcoin['Close'].shape 

for i in range(len(bitcoin)):
    M=bitcoin['Close'][i:28+i].max()
    m=bitcoin['Close'][i:28+i].min()    
    if bitcoin['Close'][i] >M:
        bitcoin['Buy'][i]=1
    elif bitcoin['Close'][i]<m:
        bitcoin['Sell'][i]=-1
bitcoin['Buy'].value_counts()        
bitcoin['Sell'].value_counts()
       
bitcoin['Close'].plot()
bitcoin['Close'].rolling(window=7).min().plot(label='min par semaine',c='r')
bitcoin['Close'].rolling(window=7).max().plot(label='max par semaine', c='g')
plt.legend()
plt.show()


"""Correction exo passé"""

# la fonction map() applique une fonction sur chaque élément d'une colonne. 
# data['âge'].map(lambda x:x+1)
def category_ages(age):
    if age<=20:
        return '<20 ans'
    elif (age >20)&(age<=30):
        return '20-30 ans'
    else:
        return '+40 ans'

data['age'].map(category_ages)

""" avec cette méthode, on peut obtenir des résultats qu'on ne pouvait pas avec l'autre car map 
traite les éléments les uns après les autres alors qu'avec diu boolean in dexing, on traite tous 
les éléments d'une colonne en mm temps. Cela signifie que si dans notre première ligne, on crée une 
string, le code va générer une erreur parce qu'à la ligne suivante, il existe des string qui ne 
peuvent être comptés."""













                