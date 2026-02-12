import matplotlib.pyplot as plt

subjects = ["Math", "English", "Science", "History"]
scores = [75, 82, 88, 90]

plt.plot(subjects, scores)
plt.title("Student Scores")
plt.xlabel("Subjects")
plt.ylabel("Marks")
plt.show()
