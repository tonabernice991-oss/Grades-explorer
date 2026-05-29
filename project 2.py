import pandas as pd
import matplotlib.pyplot as plt

df=pd.read_excel("Class grades explore.xlsx")
print(df)

Average_score=df.groupby("subject")["score"]
print(Average_score.mean())

print("Top student has:",df["score"].max())

print("\n students above 80")
students_above_80=df[df["score"]>80]
print(students_above_80)
print(students_above_80.count())

df.plot(x="name",y="score",kind="line",title="Score distribution(line)")
plt.show()



