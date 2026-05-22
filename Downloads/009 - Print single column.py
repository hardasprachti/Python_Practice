#Task - Read only single column
import pandas as p
link = 'https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv'

df = p.read_csv(link)
# print(df.columns)
print(df['Name'])
