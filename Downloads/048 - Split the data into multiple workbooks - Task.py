#Task :
# Split data based on Fare Column using loop

import pandas as p

link = 'https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv'
df = p.read_csv(link)
ew = p.ExcelWriter('046 - Output.xlsx')

x = int(df['Fare'].max()/100) + 1
print(x)

j = 0
for r in range(0,x):
    cri = (df['Fare'] >= j) & (df['Fare'] < j + 100)
    df[cri].to_excel(ew, sheet_name= str(j) + ' to ' + str(j + 100))
    #increase the j value by 100
    j = j + 100
    # j += j
ew._save()









    #1st time    0 to 100
    #2nd time   100 to 200
    #3rd time   200 to 300
