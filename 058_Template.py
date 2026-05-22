

import pandas as p
link='053-Output.xlsx'
df=p.read_excel(link)

print(df.loc[:,"Jan" : "Dec"].apply('sum',axis=0))