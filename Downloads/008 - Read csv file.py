#Task Read CSV File >>
import pandas as p
link = 'https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv'

df = p.read_csv(link)
#print(df)
#print(df.to_string())       #it will show complete data in preview
#print(df.shape)
#print(df.head())            #top 5 records
#print(df.head().to_string())
#print(df.head(10).to_string())
# print(df.tail())
# print(df.tail(2))
print(df.columns)
