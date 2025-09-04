import pyttsx3
import time
data=pyttsx3.init()
g=['sai', 'poojitha', 'keerthi', 'varsha','bhavani','swathi','bhargavi']
present_students=[]
absent_student=[]
for i in g:
    data.say(i)
    data.runAndWait()
    time.sleep(0.5)
    attendance=input(f"Type 'p' if present, 'ab' if absent for {i}: " )
    if attendance.lower()=="p":
        present_students.append([i,attendance])
        data.say(f"{i} is present")
        data.runAndWait()
    elif attendance.lower()=="ab":
        absent_student.append([i,attendance])
        data.say(f"{i} is absent")
        data.runAndWait()
print(present_students)
print(absent_student)