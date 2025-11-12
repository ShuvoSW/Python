class School:
    school_name = "Comilla High School"
    def __init__(self, name):
        self.student_name = name # Instance variable

sc1 = School("Shuvo")
sc2 = School("Joy")
School.school_name = "XYZ school"
print(sc1.school_name)        
print(sc1.student_name)        
print(sc2.school_name, sc2.student_name)        

