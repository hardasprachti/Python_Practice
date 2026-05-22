#Task - copy sheet2 data and move into new file
        #In new file the sheetname should be "Output"
#Rename  - Shift F6

import pandas as p
fp = '005 - Data.xlsx'
df = p.read_excel(fp, sheet_name= 'Sheet2')
#df.to_excel('005 - Output.xlsx', sheet_name= 'Output')
df.to_excel('005 - Output.xlsx', sheet_name= 'Output')
print('Task done')



