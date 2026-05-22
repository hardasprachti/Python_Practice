#
# tuple



import pandas as p
link = 'https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv'
df = p.read_csv(link)
gb = df.groupby('Sex')

print(len(gb))
print(gb.get_group('male').to_string())


