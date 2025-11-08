student_score= {
    "Horry":81,
    "Ron":78,
    "Hermion":99,
    "Draco":74,
    "Neville":62 ,
}
student_grade ={};
for i in student_score :
    if student_score[i]>91 and student_score[i]<=100:
        student_grade[i]="outstanding"
    if student_score[i]>81 and student_score[i]<=90:
        student_grade[i] ="exceeds Expectantion"
    if student_score[i]>71 and student_score[i]<=80 :
        student_grade[i]= "Acceptable"
    if student_score[i]<70:
        student_grade[i]= "Fail"
print (student_grade)