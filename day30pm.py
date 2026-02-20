#lets practice
import pandas as pd
import numpy as np
bios=pd.read_csv('bios.csv')
pand=pd.read_csv('pand.csv')
#print(bios.head())
#print(pand.columns)
#print(bios.tail())
#print(pand.dtypes)
#print(bios.loc[0:2,('name','born_city')])
#print(pand.iloc[0:10,1:6])
#print(bios.loc[bios['height_cm']>150,["name","born_country"]])
#print(bios[bios['height_cm']>160][["born_region","born_country"]])
#print(bios[(bios["born_country"]=="USA")&(bios['height_cm']>188)])
#print(bios['name'].str.contains("Keith"))
#print(bios[bios['born_country'].isin(['USA','UK'])&(bios['name'].str.startswith('Keith'))])
#print(bios[bios['born_country'].isin(['USA','GBR'])&(bios['name'].str.startswith('Keith'))])
#print(bios.query('born_country=="USA" and born_city=="UK"'))
#print(bios.drop(0))
#print(bios.drop(columns={'name',"born_country"}))
bios.rename(columns={'name':"haha"},inplace=True)#inplace function to changes per
print(bios.head())