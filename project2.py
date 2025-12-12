print("welcome to smart triage 1.0")
count=int(input("enter patient count"))
Name=[]
Age=[]
Temperature=[]
mainSigns=[]
severity=[]

for i in range(count):
    Name = input("enter your name")
    Age = int(input("enter your age"))
    Temperature = float(input("what is your temperature"))
    mainSigns = input("what is the main signs have you been feeling")
    severity = int(input("how severe is the pain on a scare of 1-5"))

   patient = {
  "name": Name,
"age": Age,
"temperature": Temperature,
"MainSigns": mainSigns,
"severity": severity
}
patient_record=[]

def classify_patient(patient):
    if Temperature >= 39 or mainSigns in["chest pain","breathing difficulties"] or severity >=4:
        return "HIGH"
    elif (Temperature>=37.5 and Temperature <38.9) or mainSigns==3:
        return "MEDIUM"
    else:
        return"LOW"
def assign_department(mainSigns):
    if mainSigns in ["chest pain","breathing difficulties"]:
        return "emergency"
    elif mainSigns in ["fever","cough"]:
        return "general medicine"
    elif mainSigns in ["headache","dizziness"]:
        return "neurology"
    elif mainSigns in ["stomach issues"]:
        return "gastroenterology"
    else:
        return "general clinic"

riskLevel=classify_patient(patient)
assignedDepartment=assign_department(mainSigns)

patient_record.append(patient)
print(riskLevel)
print(assignedDepartment)

totalPatient=len(patient_record)
print(totalPatient)

HIGH=0
MEDIUM=0
LOW=0
for patient in patient_record:
    if riskLevel=="HIGH":
        HIGH+=1
    elif riskLevel=="MEDIUM":
        MEDIUM+=1
    else:
        LOW+=1

print(HIGH)
print(MEDIUM)
print(LOW)





