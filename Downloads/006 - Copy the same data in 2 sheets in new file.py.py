#Copy same data into 2 sheets in outfile

#Excel Writer  - Pandas property, It will help in writing in multiple sheets

import pandas as p
ew = p.ExcelWriter('006 - Output.xlsx')
df = p.read_excel('006 - Data.xlsx', sheet_name= 'Sheet2')

df.to_excel(ew, sheet_name= 'Sheet1')
df.to_excel(ew, sheet_name= 'Sheet2')

ew._save()