import pandas as pd

df = pd.read_csv("student.csv")
print(df)
df["Total"] = df["Python"] + df["Java"] + df["Database"]
df["Average"]=df["Total"]/3
def grade(average):
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    else:
        return "F"
df["Grade"] = df["Average"].apply(grade)
def result(average):
    if average >= 40:
        return "Pass"
    else:
        return "Fail"
df["Result"] = df["Average"].apply(result)

highest = df["Average"].idxmax()
lowest = df["Average"].idxmin()
print(df.loc[highest])
print(df.loc[lowest])

class_average = df["Average"].mean()
Passed =(df["Result"] == "Pass").sum()
Failed =(df["Result"] == "Fail").sum()

print("Class average",class_average)
print("passed:",Passed)
print("failed:",Failed)
print("Highest Python marks:", df["Python"].max())
print("Highest Java marks:", df["Java"].max())
print("Highest Database marks:", df["Database"].max())

df.to_csv("results.csv", index=False)

print("Results saved successfully!")