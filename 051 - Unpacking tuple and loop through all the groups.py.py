#Task = unpacking the tuple()
# ('male', df)
#


import pandas as p
link = 'https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv'
df = p.read_csv(link)
gb = df.groupby('Sex')

p.ExcelWriter()
for key,df in gb:
    print(key,'\n', '\n', df)