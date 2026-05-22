#Task -  Read the data and create a new copy

import pandas as p
df = p.read_excel('004 - Data.xlsx')
df.to_excel('004 - Data Output.xlsx')
print("Task is successfully closed")

