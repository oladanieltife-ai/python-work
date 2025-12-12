totalStudent = int(input("how many student are in the class"))
studentNames=[]
studentScores=[]

for i in range(totalStudent):
    studentName=input("enter name for student :")
    studentNames.append(studentName)
    studentScore= float(input("enter student score:"))
    studentScores.append(studentScore)

print(studentNames)
av= sum(studentScores)/ len(studentScores)
print(av)
highest=max(studentScores)
print(highest)
lowest=min(studentScores)
print(lowest)

for studentScore in studentScores:
    if studentScore>=80:
        print("excellent")
    elif (studentScore>=50) and (studentScore<80):
        print("good")
    elif studentScore<50:
        print("need improvement")


