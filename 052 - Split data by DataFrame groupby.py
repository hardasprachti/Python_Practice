#Task = split column by groupby and move to excel
# ('male', df)
#


import pandas as p
link = 'https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv'
df = p.read_csv(link)
gb = df.groupby('Sex')

ew = p.ExcelWriter('052-Output.xlsx')
for key,df in gb:
    #print(key,'\n', '\n', df)
    df.to_excel(ew, sheet_name= key.title())
ew._save()