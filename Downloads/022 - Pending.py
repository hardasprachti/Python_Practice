#Task - Learning list comprehension
import pandas   as p

link = 'https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv'
df = p.read_csv(link)


# lst = [1,2,3]
# print(lst)
print(df['Age'].unique())

lst = [ float(d) for d in df['Age'].unique()]
print(lst)


