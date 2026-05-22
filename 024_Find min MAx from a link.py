import pandas as p

link = 'https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv'

df = p.read_csv(link)
max1 = df['Fare'].max()
max2 = max(df['Fare'])
min1 = df['Fare'].min()
min2 = min(df['Fare'])

print("Max: " + str(max1))
print("Min : " + str(min1))
print("Max2: " + str(max2))
print("Min2 : " + str(min2))
