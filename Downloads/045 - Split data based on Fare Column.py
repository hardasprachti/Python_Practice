#Task :
# Split data based on Fare Column in 3 categories o to 100, 100 to 400 and > 400

import pandas as p

link = 'https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv'
df = p.read_csv(link)
ew = p.ExcelWriter('045 - Output.xlsx')

cri = (df['Fare'] >= 0) & (df['Fare'] <= 100)
df[cri].to_excel(ew, sheet_name= '0 to 100')

cri = (df['Fare'] > 100) & (df['Fare'] <= 400)
df[cri].to_excel(ew, sheet_name= '100 to 400')

cri = (df['Fare'] > 400)
df[cri].to_excel(ew, sheet_name= '400 and more')

ew._save()