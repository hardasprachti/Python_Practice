#create dataframe having unique ages
import pandas as p



link = 'https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv'

df = p.read_csv(link)
unique_Age = df['Age'].unique()

#print(unique_Age)

# dic = {"Unique_Age": unique_Age}
# df2 = p.DataFrame(dic)
# print(df2)

df2 = p.DataFrame({"Unique":df['Age'].unique()})
print(df2)