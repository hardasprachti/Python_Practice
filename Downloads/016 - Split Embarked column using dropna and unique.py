#Task - Create sheets for embarked
import pandas as p

link = 'https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv'
ew = p.ExcelWriter('016 - Output.xlsx')
df = p.read_csv(link)

Embarkdes = df['Embarked'].dropna().unique()

for e in Embarkdes:
    cri = df['Embarked'] == e
    df[cri].to_excel(ew, sheet_name= e)
ew._save()
