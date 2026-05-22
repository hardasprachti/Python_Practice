#Task : Create pivot table
import pandas as p
link = 'https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv'
df = p.read_csv(link)

pt = df.pivot_table('Age', 'Sex')
print(pt)