#learning list comprehension
import pandas as p



link = 'https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv'

df = p.read_csv(link)
unique_Age = df['Age'].unique()

#lst = [u for u in unique_Age]

lst = [float(u) for u in unique_Age] # int is not acceptd as it has nAn values in it.

print(lst)