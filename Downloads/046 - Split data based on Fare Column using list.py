#Task :
# Split data based on Fare Column in 3 categories o to 100, 100 to 400 and > 400

import pandas as p

link = 'https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv'
df = p.read_csv(link)
ew = p.ExcelWriter('046 - Output.xlsx')

lst = [[0,100], [101,200], [201,300], [301,400], [401,500], [501,600]]
for l in lst:
    # print(l[0])
    print(l[1])
    cri = (df['Fare'] >= l[0]) & (df['Fare'] <= l[1])
    df[cri].to_excel(ew, sheet_name= str(l[0]) +  ' to ' + str(l[1]))
ew._save()