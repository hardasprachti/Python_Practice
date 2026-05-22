import pandas as p
df=p.DataFrame()
df['Name']=['a','s','d']
df['Sales']=[1,2,3,]

dic={"Name":['k','l,'m'], "Sales":[7,8,9]}
df1=p.DataFrame(dic)
print(df1)