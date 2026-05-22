#Task - Creating new Column
import pandas   as p

link = 'https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv'
df = p.read_csv(link)
df['New Fare'] = df['Fare'] * (1.10)        #creating new column in DF

print(df[['Name', 'Fare', 'New Fare']])