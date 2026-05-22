#Task - Copy data but name the new file with Region name
# + sign for concatenate

import pandas as p
#text = input("Enter any value as text:")
region = 'West'

df = p.read_excel('007 - Data.xlsx')
ew = p.ExcelWriter('007 - ' +  region + ' Output.xlsx')
#ew = p.ExcelWriter('007 - ' +  text + ' Output.xlsx')
df.to_excel(ew)

ew._save()



