#Task - Create sheets for embarked
import pandas as p

link = 'https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv'
ew = p.ExcelWriter('015 - Output.xlsx')

df = p.read_csv(link)
# print(df.columns)
# print(df['Embarked'].unique())

Embarkeds = ['S', 'C', 'Q']
for e in Embarkeds:
    cri = df['Embarked'] == e
    df[cri].to_excel(ew, sheet_name= e)
ew._save()