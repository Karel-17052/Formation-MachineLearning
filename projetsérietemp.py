# -*- coding: utf-8 -*-
"""
Created on Thu Jul 31 18:17:46 2025

@author: karel
"""

import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
doc= pd.read_excel("C:\\Users\\karel\\OneDrive\\Bureau\\ISEP1\\2nd semestre2024\\Série temporelle\\Projet Séries temporelles\\Projet Séries temporelles\\Base.xlsx")
doc.head()
doc= pd.read_excel("C:\\Users\\karel\\OneDrive\\Bureau\\ISEP1\\2nd semestre2024\\Série temporelle\\Projet Séries temporelles\\Projet Séries temporelles\\Base.xlsx",index_col='Date',parse_dates=True)
doc_2015 = doc.loc[doc.index.year == 2015]

plt.figure(figsize=(12,8))
doc['IPI_CI'].plot(label='IPICI', c='blue')
doc['IPI_CI'].rolling(window=12).mean().plot(label='MM12')
doc['IPI_CI'].ewm(alpha=0.5).mean().plot(label='lis expo sple alpha=0.5',ls=':')

plt.legend()
plt.show()




























