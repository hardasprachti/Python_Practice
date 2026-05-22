#Task - Get the file from other location usig r - means raw string

#r means raw string
#by putting r we are saying this \ is not an escape key - \s\t
import pandas as p

# df = p.read_excel(r"D:\Pankaj BK\AFCKS Trainings\PJPY004-13 Sept\pythonProject1\003\003 - Data.xlsx")
#Below is not recommended******
# df = p.read_excel("D:/Pankaj BK/AFCKS Trainings/PJPY004-13 Sept/pythonProject1/003/003 - Data.xlsx")

df = p.read_excel("003/003 - Data.xlsx")
print(df)

