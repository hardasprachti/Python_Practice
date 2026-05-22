#Task - survived in survive sheet, others in other sheet

import pandas as p
link = 'https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv'
ew = p.ExcelWriter('013 - Output.xlsx')

df = p.read_csv(link)

#Filter survived and move
df[df['Survived'] == 1].to_excel(ew, sheet_name= 'Survived')

#Filter others and move
df[df['Survived'] == 0].to_excel(ew, sheet_name= 'Others')

ew._save()