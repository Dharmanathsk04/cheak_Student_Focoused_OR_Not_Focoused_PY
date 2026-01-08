import matplotlib.pyplot as plt
from sklearn.linear_model import LogisticRegression

X = [
    
     [5,2,7,90],
     [1,6,5,60],
     [4,3,8,85],
     [2,4,7,50],
     [6,1,8,95]
]

Y=[1,0,1,0,1]

model = LogisticRegression()
model.fit(X,Y)


new_student = [[3, 4, 7, 80]]

result = model.predict(new_student)

print("Prediction : ","focoused" if result[0] == 1 else "not focoused")


study_hours = [row[0] for row in X]

plt.bar(range(len(study_hours)),study_hours)

plt.xlabel("Student")
plt.ylabel("Study hours")
plt.title("Study hours per student")

plt.show()


focoused = Y.count(1)

not_focoused = Y.count(0)

labels = ["focoused","Not focoused"]




colors = ["green","red"]  

plt.pie(
    
        sizes,
        labels = labels,
        colors = colors,
        autopct = "%1.1f%%"
        
)

sizes = [focoused,not focoused]

plt.pie(sizes,labels = labels, autopct = '%1.1f%%')

plt.title("Focous Distibution of students")

plt.show()


