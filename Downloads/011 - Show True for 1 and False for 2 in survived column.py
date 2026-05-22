#Task - Show True for 1 and False for 2 in survived column

#For comparison multiple =
import pandas as p
link = 'https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv'
df = p.read_csv(link)

cri = df['Survived'] == 1
print(cri)