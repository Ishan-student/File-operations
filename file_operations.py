def calculate_grade(p):
    if type(p) in [int,float]:
        if p>=90:
            return 'A'
        elif p  in range(80,90):
            return 'B'
        elif p  in range(70,80):
            return 'C'
        elif p  in range(60,70):
            return 'D'
        elif p  in range(50,60):
            return 'E'
        else:
            return 'Fail'
    else:
        return 'Invalid Input'
def input_student_details():
    nm = input('Enter your name\n')
    r = float(input('Enter your roll number\n'))
    p = float(input('Enter your phone number\n'))
    address=input('Enter your city\n')
    marks={}
    n=int(input('Enter the total number of subject\n'))
    sm=0
    for i in range(n):
        s=input('Enter subject name\n')
        m=float(input('Enter your marks\n'))
        marks[s]=m
        sm+=m
    tp=sm/(n*25)*100
    grade=calculate_grade(tp)
    
    return [nm,r,p,marks,tp,grade]

def save_to_file(d):
    import csv
    fo=open('student.csv','a',newline='')
    w=csv.writer(fo)
    w.writerow(d)
    fo.flush()
    fo.close()

def display_all():
    try:
        import csv
        fo=open('student.csv','r',newline='')
        r=csv.reader(fo)
        for i in r:
            print(i)
        fo.close()
    except FileNotFoundError:
        fo=open('student.csv','w',newline='')
        l=['Name','Roll no','Phone no','Subject:Marks','Percentage','Grade']
        fo.flush()
        fo.close()
#Main
while True:
    print('''\t1.Add student
                2.Display All
                3.Exit''')
    c=float(input('Enter your choice\n'))
    if c==1:
        data=input_student_details()
        
        save_to_file(data)
    elif c==2:
        display_all()
    elif c==3:
        break
else:
    print('Invalid Input')
