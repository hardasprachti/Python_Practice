import pandas as p

link = 'https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv'

df = p.read_csv(link)
mx = max(df['Age'])
mn = min(df['Age'])

dic = {'Min': [mn], 'Max': [mx]}

df1 = p.DataFrame(dic)
print(df1)
# print("Max: " + str(max))
# print("Min : " + str(min))
