#Task - Create sheets for embarked
import pandas as p

link = 'https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv'
df = p.read_csv(link)
ew = p.ExcelWriter('017name - Output.xlsx')
pclasss = df['Pclass'].unique()
for c in pclasss:
    if not p.isna(c):                       #p.isna is checking wheter e is blank or not
        cri = df['Pclass'] == c
        df[cri].to_excel(ew, sheet_name =str(c), index=False)
ew._save()