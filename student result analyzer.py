import numpy as np
import matplotlib.pyplot as plt

# Generate random marks for 10 students in 4 subjects.
# Range : 40 - 100
students = ["Student1","Student2","Student3","Student4","Student5","Student6","Student7","Student8","Student9","Student10"]
marks=np.random.randint(40,101, size=(10,4))
subjects = ["Math","Science","English","Sanskrit"]

print("\n Marks of students:")
print("---------------------------------------------------------")
print("Student\t\t","\t".join(subjects))

for i in range(len(students)):
    print(f"{students[i]:<10}\t", "\t".join(map(str,marks[i])))
    
student_avg = np.mean(marks, axis=1)
subject_avg = np.mean(marks, axis=0)

# Find overall topper and lowest scorer
topper_index = np.argmax(student_avg)
lowest_index = np.argmin(student_avg)

print("\n Topper:", students[topper_index], "with average marks:", round(student_avg[topper_index],2))
print("Lowest Scorer:", students[lowest_index], "with average marks:", round(student_avg[lowest_index],2))

# Best and weakest subject
best_subject = subjects[np.argmax(subject_avg)]
weakest_subject = subjects[np.argmin(subject_avg)]

print("\n Best Performing Subject:", best_subject)
print("\n Weakest Performing Subject:", weakest_subject)


# Grade distribution
grades = []
for avg in student_avg:
    if avg>=90:
        grades.append("A+")
    elif avg>=80:
        grades.append("A")
    elif avg>=70:
        grades.append("B")
    elif avg>=60:
        grades.append("C")
    else:
        grades.append("D")
        
unique,counts = np.unique(grades, return_counts=True)
grade_distribution = dict(zip(unique.tolist(),counts.tolist()))

print("\n Grade Distribution:" , grade_distribution)

#Visualize subject-wise average marks

plt.figure(figsize=(6,4))
plt.bar(subjects,subject_avg,color="lightgreen",edgecolor="black")
plt.title("Subject-wise Average Marks")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.show()

# Display subject toppers

print("\n Subject-wise Toppers:")
for i in range(len(subjects)):
    topper = np.argmax(marks[:,i])
    print(f"{subjects[i]}: {students[topper]} ({marks[topper][i]})")
    
    
print("\n Analysis Complete!")




