#030 ***
import pandas as p
link = 'https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv'
df = p.read_csv(link)
# print(df['Survived'].value_counts())

#031 ****************
# cri = df['Survived'] == 1
# print(df[cri]['Survived'].count())
#
# cri = df['Survived'] == 0
# print(df[cri]['Survived'].count())


#032 *********************
# print(df['Sex'].value_counts())

#033 ***************************
# m = df['Sex'] == 'male'
# print(df[m]['Fare'].sum())

# df.to_excel('Outputfile.xlsx')

#034 ************************
# cri = (df['Sex'] == 'male') & (df['Pclass'] == 3)
# print(df[cri]['Sex'].count())

#035 ******************************
# cri = (df['Sex'] == 'male') & (df['Pclass'] == 3)
# print(df[cri]['Fare'].sum())


#036 *****************************
# cri = (df['Sex'] == 'male') & (df['Pclass'] == 3)
# print(df[cri]['Fare'].mean())

#037 *******************************
# cri = (df['Age'] >= 20) & (df['Age'] <= 30) & (df['Survived'] == 1)
# print(df[cri]['PassengerId'].count())

#038 ********************************
# cri = df['Survived'] == 1
# lst = [d for d in df[cri]['Age'] if d >= 20 and d <= 30]
# print(len(lst))


#039 *****************************
# cri = (df['Age'] >= 50) & (df['Age'] <= 80) & (df['Survived'] != 1) & (df['Sex'] == 'male')
# print(df[cri]['PassengerId'].count())


#040 ***********************

# ew = p.ExcelWriter('040 - Recap output.xlsx')
# print(df.columns)
# cols = ['PassengerId', 'Survived', 'Pclass', 'Name', 'Sex', 'Age', 'SibSp',
#        'Parch', 'Ticket', 'Fare']
#
# for d in df['Survived'].unique():
#     cri = df['Survived'] == d
#     if d == 0:
#         shname = 'Not Survived'
#     else:
#         shname = 'Survived'
#
#     df[cri][cols].to_excel(ew, sheet_name = shname)
# ew._save()

#040 ***********************
# ew = p.ExcelWriter('040 - Recap output.xlsx')
# print(df.columns)
# cols = [d for d in df.columns if d != 'Cabin' and d != 'Ticket']         #list comprehension **************
#
# for d in df['Survived'].unique():
#     cri = df['Survived'] == d
#     if d == 0:
#         shname = 'Not Survived'
#     else:
#         shname = 'Survived'
#
#     df[cri][cols].to_excel(ew, sheet_name = shname)
# ew._save()

# 041 ***************
ew = p.ExcelWriter('040 - Recap output.xlsx')
print(df.columns)
cols = df.columns.tolist()
cols.remove('Fare')
cols.remove('Embarked')
cols.remove('Parch')

for d in df['Survived'].unique():
    cri = df['Survived'] == d
    if d == 0:
        shname = 'Not Survived'
    else:
        shname = 'Survived'

    df[cri][cols].to_excel(ew, sheet_name = shname)
ew._save()















