
#Get the max age learning Dictionary and  blank dataframe

import pandas as p

#Name           Sales
#Manoj          100
#Aditya         200
#Prachti        300
df = p.DataFrame()
print(df)

#Way 1
# df['Name'] = ['Deepak', 'imran', 'Jinu']
# df['Sales'] = ['10', '20', '30']
# print(df)

#way2 --using dictionary
dic = {"Name" : ['Deepak', 'imran', 'Jinu'], 'Sales' : ['100', '200', '300']}
print(dic)
df = p.DataFrame(dic)
print(df)


