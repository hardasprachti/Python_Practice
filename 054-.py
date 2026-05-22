import pandas as p
link = 'https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv'
df = p.read_csv(link)
ew=p.ExcelWriter('053-Output.xlsx')
lst=df['Embarked'].dropna().unique()
gb = df.groupby('Embarked', dropna=False)
for key, df1 in gb:
    if key in lst:
        shtname=key
    else:
        shtname='BLANK'
    df1.to_excel(ew,sheet_name= shtname)
ew._save()

