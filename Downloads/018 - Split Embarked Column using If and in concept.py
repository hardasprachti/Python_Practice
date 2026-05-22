#Task - Create sheets for embarked
import pandas as p

link = 'https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv'
ew = p.ExcelWriter('017 - Output.xlsx')
df = p.read_csv(link)

lst = df['Embarked'].dropna().unique()   #S,C,Q

for e in df['Embarked'].unique():       #S,C,Q,nan
    if e in lst:
        cri = df['Embarked'] == e
        df[cri].to_excel(ew, sheet_name= e)
ew._save()