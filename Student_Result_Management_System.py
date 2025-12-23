
choose = "yes"
students = []

while choose == "yes":
    print("take student data")
    name = input("enter the student name:")
    telugu = int(input("enter the Telugu marks:"))
    if telugu < 0 or telugu > 10:
        print("Invalid Telugu Marks")
    else:
        hindi = int(input("enter the Hindi marks:"))
        if hindi < 0 or hindi > 10:
            print("Invalid Hindi Marks")
        else:
            english = int(input("enter the English marks:"))
            if english < 0 or english > 10:
                print("Invalid English Marks")
            else:
                maths = int(input("enter the Maths marks:"))
                if maths < 0 or maths > 10:
                    print("Invalid Maths Marks")
                else:
                    science = int(input("enter the Science marks:"))
                    if science < 0 or science >10:
                        print("Invalid Science Marks")
                    else:
                        social = int(input("enter the Social marks:"))
                        if social < 0 or social > 10:
                            print("Invalid Social Marks")
                        else:
                            total = telugu+hindi+english+maths+science+social
                            avg = round(total/6,1)

                            if avg >= 9 and avg <= 10:
                                grade = 'O'
                            elif avg >= 8 and avg <= 8.9:
                                grade = 'A'
                            elif avg >= 7 and avg <= 7.9:
                                grade = 'B'
                            elif avg >= 6 and avg <= 6.9:
                                grade = 'C'
                            elif avg >= 5 and avg <= 5.9:
                                grade = 'D'
                            else:
                                grade = 'F'  
                            if avg >= 5:
                                result = "PASS"
                            else:
                                result = "FAIL"
                           
                            student = {
                                'Name': name,
                                "Telugu":telugu,
                                "Hindi":hindi,
                                "English":english,
                                "Maths":maths,
                                "Science":science,
                                "Social":social,
                                "Total":total,
                                "Average":avg,
                                "Grade": grade,
                                "Result":result
                            }
                            students.append(student)
                            
                            print("-----------------------------------")
                            print("\tREPORT CARD")
                            print("-----------------------------------")
                            print("Name     :",name )
                            print("Telugu   :",telugu)
                            print("Hindi    :",hindi)
                            print("English  :",english)
                            print("Maths    :",maths)
                            print("Science  :",science)
                            print("Social   :",social)
                            print("-----------------------------------")
                            print("Total Marks:",total)
                            print("Average    :",avg)
                            print("Grade:",grade)
                            print("Result:",result)
                            print("-----------------------------------")
    choose = input("add another student: (yes/no)").lower()
for i in students:
    print(i)
    
    
