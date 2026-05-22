#Task - Create sheets for embarked
import pandas as p

link = 'https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv'
ew = p.ExcelWriter('017 - Output.xlsx')
df = p.read_csv(link)

Embarkeds = df['Embarked'].unique()
for e in Embarkeds:
    if not p.isna(e):                       #p.isna is checking wheter e is blank or not
        cri = df['Embarked'] == e
        df[cri].to_excel(ew, sheet_name = e )
ew._save()