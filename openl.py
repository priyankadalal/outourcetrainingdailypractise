import openpyxl
import pandas as pd
import matplotlib.pyplot as plt


wb= openpyxl.Workbook()
ws=wb.active
ws.title= "student"

ws.append(["name","math","science","english","computer"])
ws.append(["Rahul",85,90,98,70])
ws.append(["Riya",63,78,49,87])
ws.append(["Leo",82,78,41,97])
ws.append(["Mansi",88,97,57,45])
ws.append(["Rai",87,65,79,15])
ws.append(["Anu",78,48,15,75])
ws.append(["RPranjal",45,97,65,23])
ws.append(["Ritu",47,87,96,30])
ws.append(["Ram",85,90,71,40])

wb.save("student.xlsx")
print("excel file is created")

df= pd.read_excel("student.xlsx")
print("Data Loaded")
print(df)

df["average"]=df[["math","science","english","computer"]].mean(axis=1)
print(df[["name","average"]])

df["result"]=df["average"].apply(lambda x:"pass" if x>=60 else "fail")
print(df[["name","average","result"]])


lowest=df.loc[df["average"].idxmin()]
print(f"lowest{lowest["name"]}- {lowest["average"]}")
print(f"Class average: {df['average'].mean():.2f}")

plt.figure(figsize=(10,6))
plt.bar(df['name'],df['average'],color="skyblue")
plt.title('students average marks')
plt.xlabel("Students")
plt.ylabel("Average marks")
plt.legend()
plt.show()

#saving the result
df.to_excel("result.xlsx", index=False)
print("\n Result saved")