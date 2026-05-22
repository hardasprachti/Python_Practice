#Task : Create 2 sheets of Male/Female and have pivot of Pclass

import pandas as p
from openpyxl.chart.title import Title

link = 'https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv'
df = p.read_csv(link)
ew = p.ExcelWriter('044 - Output.xlsx')

for d in df['Sex'].unique():
    cri = df['Sex'] == d
    df[cri].pivot_table('Age', 'Pclass').to_excel(ew, sheet_name= d.upper() )
ew._save()


#d.upper()
#d.title()
#d.lower()

#Male                   #Female
#pclass  age            #pclass  age
# 1         40         # 1         10
# 2         20         # 2         30
# 3         10         # 3         05


