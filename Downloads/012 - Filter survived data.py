#Task - Filter only survived cases

#For comparison multiple =
import pandas as p
link = 'https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv'
df = p.read_csv(link)

# print(df.columns)
cri = df['Survived'] == 1
print(df[cri])                      #it will pull only true conditions