#Task - Read Multiple Columns single column

#Renaming the file >> SHIFT F6
#list is required to store multiple vlaues. list symbole []
import pandas as p
link = 'https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv'

df = p.read_csv(link)
# print(df.columns)
cols = ['PassengerId', 'Pclass', 'Age']     #we are storing values in variable cols
print(df[cols].to_string())
# print(df[['PassengerId', 'Pclass', 'Age']])