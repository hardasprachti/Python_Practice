import pandas as p


#Particulars
#Max    0.4
#Min    512
link = 'https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv'

df = p.read_csv(link)
mx = max(df['Age'])
mn = min(df['Age'])

dic = {'Particulars': ["Max","min"] ,'Values' :[mx,mn]}

df1 = p.DataFrame(dic)
print(df1)
# print("Max: " + str(max))
# print("Min : " + str(min))
