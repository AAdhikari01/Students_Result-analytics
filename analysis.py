import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df=pd.read_csv("StudentsPerformance.csv")
print(df.head())#now we need to see if any of these have impact oon the score of the students
#print(df.describe())
#column transformation
#analysis
#gender distributon ko basis ma chart
ax=sns.countplot(data=df,x="gender")#not exact vlaue is shown 
ax.bar_label(ax.containers[0])#for exact value
plt.title("gender plot")
plt.show()#data=df → use the DataFrame named df,x="gender" → count how many rows have each gender (Male, Female, Other, etc.)
#here the no. of females is greater tha no.of males 
#effect ofparents edu in students through grpby-split data into grps based oncolumn
gb=df.groupby("parental level of education").agg({"math score":"mean","reading score":"mean","writing score":"mean"})
print(gb)
sns.heatmap(gb)
plt.title("parents edu vs score")
plt.show()
#form aboveheatmap the edu of parents have impacton scores
print(df["race/ethnicity"].unique())
#grp A data
groupA=df.loc[(df["race/ethnicity"]=="group A")].count()#count of each column of A
print(groupA)
groupB=df.loc[(df["race/ethnicity"]=="group B")].count()#count of each column of A
print(groupB)
groupC=df.loc[(df["race/ethnicity"]=="group C")].count()#count of each column of A
print(groupC)
groupD=df.loc[(df["race/ethnicity"]=="group D")].count()#count of each column of A
print(groupD)
groupE=df.loc[(df["race/ethnicity"]=="group E")].count()#count of each column of A
print(groupE)
l=["group A","group B","group C","group D","group E"]#for label in piechart
mlist=[groupA["race/ethnicity"],groupB["race/ethnicity"],groupC["race/ethnicity"],groupD["race/ethnicity"],groupE["race/ethnicity"]]
plt.pie(mlist,labels=l,autopct="%1.2f%%")#autopct for %
plt.title("piechart for ethnic grps")
plt.show()
            
