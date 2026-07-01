#SIMPLE STUDENT DATABASE
student_db = {}

print('WELCOME TO XYZ SCHOOL DATABASE')
n = int(input('ENTER THE NUMBER OF STUDENTS TO BE ADDED:'))

for i in range(n):
    print('Entering the details of student #',i+1,'---')
    roll = int(input('Enter the roll number of student:'))
    name = input('Enter the name of student:')
    phy = int(input('Enter Physics marks of student out of 100:'))
    chem = int(input('Enter chemistry marks of student out of 100:'))
    maths = int(input('Enter Maths marks of student out of 100:'))

    #storing data in tuple
    student_details = (name , phy , chem , maths)

    student_db[roll] = student_details

print('DATABSE FILLED SUCCESSFULLY')
print(student_db)

print('STUDENTS REPORT CARD----')
for roll , details in student_db.items():
    name ,phy,chem,maths = details

    avg_marks = (phy+chem+maths)/3

    print('roll number:',roll,'| NAME:',name)
    print('MARKS IN PHYSICS:', phy)
    print('MARKS IN CHEMISTRY:', chem)
    print('MARKS IN MATHS:', maths)
    print('AVERAGE MARKS:', round(avg_marks,2),'%')

print()
    
    
