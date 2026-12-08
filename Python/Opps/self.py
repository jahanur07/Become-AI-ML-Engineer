class Student:
  def __init__(self,name,rollNo,marks):
    self.name=name
    self.rollNo=rollNo
    self.marks=marks
    
s1=Student("Sweety",1,300)

print(s1.rollNo)
print(s1.name)
s1.marks=900
print(s1.marks)