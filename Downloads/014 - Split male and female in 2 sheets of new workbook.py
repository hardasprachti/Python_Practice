#Task - Create sheets for survived and not survived using loop
import pandas as p
from pandas.io.formats.info import frame_see_also_sub

link = 'https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv'
df = p.read_csv(link)
ew = p.ExcelWriter('014 - Output.xlsx')

genders = ['male', 'female']

for g in genders:
    cri = df['Sex'] == g
    df[cri].to_excel(ew, sheet_name= g)
    #print( f'{g} \n {df[cri]}')#make your criterias
    print(g + '\n '+ str(df[cri]))  # make your criterias
ew._save()


#pip install pandas

