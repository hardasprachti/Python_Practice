#task: create pivot table  replicate in column relkativefitnes in values and grop and treatment in rows


import pandas as p
df = p.read_csv("049 - TradeoffData.csv")
#print(df.to_string())


pt = df.pivot_table('RelativeFitness', ['Group','Treatment'], 'Replicate')
print(pt)
