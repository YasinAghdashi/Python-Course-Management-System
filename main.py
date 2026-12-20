class CLI:

    def show_main_menu(self):
         print("\n")
         print("=" * 50)
         print("          COURSE MANAGEMENT SYSTEM")
         print("=" * 50)

         print("\n  [1] Student Management")
         print("  [2] Course Management")
         print("  [3] Teacher Management")

         print("\n" + "-" * 50)
         print("  [0] Exit")
         print("=" * 50)
         
         
         
        
    def student_menu(self):
        from models import student as std , certificate as ctf
        print("\n")
        print("=" * 50 , )
        print( " "*16+"STUDENT MANAGEMENT")
        print("=" * 50)

        print("\n  [1] Reagester Student")
        print("  [2] Show Student Information")
        print("  [3] Add Certificate to Student")

        print("\n" + "-" * 50)
        print("  [0] Back To Menu")
        print("=" * 50)
        
        number = int(input("Enter a number : "))
        if  number == 1 :
            print("\n")
            print("=" * 50 , )
            print( " "*16+"STUDENT MANAGEMENT")
            print("=" * 50)

            name = input("\n  [1] Enter the student's name (enter 0 for back) :  ") 
            if  name.isdigit() and int(name) == 0 : 
               return self.student_menu() 
            age = int(input("  [2] Enter the student's age (please enter only digits) :  "))
            student_id =  input("  [3] Enter the student's id :  ")

            print("\n" + "-" * 50)
            print("  [0] Back To Menu")
            print("=" * 50)
            student = std.Student(name, age, student_id)
            std.students.append(student)
            self.student_menu()
        elif number == 2 :
            print("\n")
            print("=" * 50 , )
            print( " "*16+"STUDENT MANAGEMENT")
            print("=" * 50)
            i = 0
            for st in std.students:
                i += 1
                print(f"  [{i}] {st}")
            
            print("\n" + "-" * 50)
            print("  [0] Back To Menu")
            print("=" * 50)
            
            number = int(input("Enter a number : "))
            self.student_menu()
            # if number == 0 :
            #     self.student_menu()
            # else:
            #     raise ValueError("please enter only 0 to back")
        elif number == 3 :
            print("\n")
            print("=" * 50 , )
            print( " "*16+"STUDENT MANAGEMENT")
            print("=" * 50)


            print("\n  [1] Add Certificate to Student ")
            print("  [2] Show Student's Certificate")

            print("\n" + "-" * 50)
            print("  [0] Back To Menu")
            print("=" * 50)
            number = int(input("Enter a number : "))
            if  number == 1 :
                print("\n")
                print("=" * 50 , )
                print( " "*16+"STUDENT MANAGEMENT")
                print("=" * 50)

                name = input("\n  [1] Enter the Certificate's name (enter 0 for back) :  ") 
                if  name.isdigit() and int(name) == 0 : 
                   return self.student_menu() 
                issure = input("  [2] Enter the Certificate's issure :  ")
                issure_date =  input("  [3] Enter the Certificate's issure_date :  ")
                certificate = ctf.Certificate(name, issure, issure_date)
                i = 0
                for st in std.students:
                    i += 1
                    print(f"  [{i}] {st}")
                student_number = int(input(f"  [4] Enter the number of student or 0 for back(only in range (0 ,{len(std.students)})) :  "))
                if student_number >= 1 and student_number <= len(std.students):
                    student_number = student_number -1 if student_number > 0 else student_number
                    student = std.students[student_number]
                else:
                      return self.course_menu()
                      raise ValueError("enter number in the range")
                student.add_certificate(certificate)
                self.student_menu()
            if number == 2 :
                print("\n")
                print("=" * 50 , )
                print( " "*16+"STUDENT MANAGEMENT")
                print("=" * 50)
                i = 0
                for st in std.students:
                    i += 1
                    print(f"  [{i}] {st}")
                student_number = int(input(f"  [4] Enter the number of student or 0 for back(only in range (0 ,{len(std.students)})) :  "))
                if student_number >= 1 and student_number <= len(std.students):
                    student_number = student_number -1 if student_number > 0 else student_number
                    student = std.students[student_number]
                    student.show_certificates()
                else:
                      return self.course_menu()
                      raise ValueError("enter number in the range")
            
        elif number == 0 :
            self.run()
        else:
            self.run()
            raise ValueError("enter a number in range (1 , 2)")

    def course_menu(self):
        from models import course as crs , teacher as tch , student as std
     
        print("\n")
        print("=" * 50  )
        print( " "*16+"COURSE MANAGEMENT")
        print("=" * 50)

        print("\n  [1] Create Course")
        print("  [2] Add Student to Course")
        print("  [3] Remove Student from Course")
        print("  [4] Show Course Students")

        print("\n" + "-" * 50)
        print("  [0] Back To Menu")
        print("=" * 50)
        
        number = int(input("Enter a number : "))
        
        if number == 1 :
            print("\n")
            print("=" * 50 , )
            print( " "*16+"COURSE MANAGEMENT")
            print("=" * 50)

            name = input("\n  [1] Enter the course's name (enter 0 for back) :  ") 
            if  name.isdigit() and int(name) == 0 : 
                return self.course_menu() 
            capacity = int(input("  [2] Enter the course's capacity (please enter only digits) :  "))
            i = 0
            for tc in tch.teachers:
                i += 1
                print(f"         [{i}] {tc}")
            teacher_number = int(input(f"  [3] Enter the number of teacher or 0 for back (only in range (0 ,{len(tch.teachers)})) :  "))
            if teacher_number >= 1 and teacher_number <= len(tch.teachers):
                teacher_number = teacher_number -1 if teacher_number > 0 else teacher_number
                teacher = tch.teachers[teacher_number]
            elif teacher_number == 0 :
               return self.course_menu()
            else:
                return self.course_menu()
                raise ValueError("enter number in range")

            print("\n" + "-" * 50)
            print("  [0] Back To Menu")
            print("=" * 50)
            course = crs.Course(name, teacher, capacity)
            crs.courses.append(course)
            self.course_menu()
        elif number == 2 :
            print("\n")
            print("=" * 50 , )
            print( " "*16+"COURSE MANAGEMENT")
            print("=" * 50)

            i = 0
            for cr in crs.courses:
               i += 1
               print(f"[{i}] {cr}")
            course_number = int(input(f"  [3] Enter the number of course or 0 for back (only in range (0 ,{len(crs.courses)})) :  "))
            if course_number >= 1 and course_number <= len(crs.courses):
               course_number = course_number -1 if course_number > 0 else course_number
               course = crs.courses[course_number]
            elif course_number == 0:
                return self.course_menu()
            else:
                  return self.course_menu()
                  raise ValueError("enter number in the range")
            
            i = 0
            for st in std.students:
                i += 1
                print(f"         [{i}] {st}")
            student_number = int(input(f"  [4] Enter the number of student or 0 for back(only in range (0 ,{len(std.students)})) :  "))
            if student_number >= 1 and student_number <= len(std.students):
                student_number = student_number -1 if student_number > 0 else student_number
                student = std.students[student_number]
            else:
                  return self.course_menu()
                  raise ValueError("enter number in the range")
            print("\n" + "-" * 50)
            print("  [0] Back To Menu")
            print("=" * 50)
            crs.courses[course_number].add_student(student)
            self.course_menu()
            
        elif number == 3 :
            print("\n")
            print("=" * 50 , )
            print( " "*16+"COURSE MANAGEMENT")
            print("=" * 50)

            i = 0
            for cr in crs.courses:
               i += 1
               print(f"[{i}] {cr}")
            course_number = int(input(f"  [3] Enter the number of course or 0 for back (only in range (0 ,{len(crs.courses)})) :  "))
            if course_number >= 1 and course_number <= len(crs.courses):
               course_number = course_number -1 if course_number > 0 else course_number
               course = crs.courses[course_number]
            elif course_number == 0 :
               return self.course_menu()
            else:
                  return  self.course_menu()
                  raise ValueError("enter number in the range")
            
            i = 0
            for st in course:
                i += 1
                print(f"         [{i}] {st}")
            student_number = int(input(f"  [4] Enter the number of student or 0 for back(only in range (0 ,{len(std.students)})) :  "))
            if student_number >= 1 and student_number <= len(std.students):
                student_number = student_number -1 if student_number > 0 else student_number
                student = std.students[student_number]
            else:
                  return self.course_menu()
                  raise ValueError("enter number in the range")
            print("\n" + "-" * 50)
            print("  [0] Back To Menu")
            print("=" * 50)
            crs.courses[course_number].remove_student(student)
            self.course_menu()
            
        elif number == 4 :
            print("\n")
            print("=" * 50 , )
            print( " "*16+"COURSE MANAGEMENT")
            print("=" * 50)

            i = 0
            for cr in crs.courses:
               i += 1
               print(f"[{i}] {cr}")
            course_number = int(input(f"  [3] Enter the number of course or 0 for back (only in range (0 ,{len(crs.courses)})) :  "))
            if course_number >= 1 and course_number <= len(crs.courses):
               course_number = course_number -1 if course_number > 0 else course_number
               course = crs.courses[course_number]
               i = 0
               for st in course:
                   i += 1
                   print(f"         [{i}] {st}")
            elif course_number == 0 :
                   self.course_menu()
            else:
                  self.course_menu()
                  raise ValueError("enter number in the range")
            
            
            # number = int(input("  [4] Enter the number 0 for back :  "))
            # if number == 0:
            #     self.course_menu()
            # else:
            #       self.course_menu()
            #       raise ValueError("enter number in the range")
            # print("\n" + "-" * 50)
            # print("  [0] Back To Menu")
            # print("=" * 50)
            # number = int(input("Enter a number : "))
            # if number == 0 :
            #     self.course_menu()
            # else:
            #     raise ValueError("please enter only 0 to back")
            # self.course_menu()
        elif number == 0 :
            self.run()
        else:
            self.run()
            raise ValueError("enter a number in range (1 , 4)")
        

    def teacher_menu(self):
        from models import teacher as tch
        print("\n")
        print("=" * 50 , )
        print( " "*16+"TEACHER MANAGEMENT")
        print("=" * 50)

        print("\n  [1] Reagester Teacher")
        print("  [2] Show Teacher Information")

        print("\n" + "-" * 50)
        print("  [0] Back To Menu")
        print("=" * 50)
        
        number = int(input("Enter a number : "))
        if  number == 1 :
            print("\n")
            print("=" * 50 , )
            print( " "*16+"TEACHER MANAGEMENT")
            print("=" * 50)

            name = input("\n  [1] Enter the teacher's name (enter 0 for back) :  ") 
            if  name.isdigit() and int(name) == 0 : 
                return self.teacher_menu() 
            age = int(input("  [2] Enter the teacher's age (please enter only digits) :  "))
            teacher_id =  input("  [3] Enter the teacher's id :  ")
            specialty =  input("  [4] Enter the teacher's specialty :  ")
            salary_per_course =  int(input("  [5] Enter the teacher's salary per course (only digits) :  "))

            print("\n" + "-" * 50)
            print("  [0] Back To Menu")
            print("=" * 50)
            teacher = tch.Teacher(name, age, teacher_id, specialty, salary_per_course)
            tch.teachers.append(teacher)
            self.teacher_menu()
        elif number == 2 :
            print("\n")
            print("=" * 50 , )
            print( " "*16+"TEACHER MANAGEMENT")
            print("=" * 50)
            i = 0
            for tc in tch.teachers:
                i += 1
                print(f"  [{i}] {tc}")
            
            print("\n" + "-" * 50)
            print("  [0] Back To Menu")
            print("=" * 50)
            
            number = int(input("Enter a number : "))
            if number == 0 :
                self.teacher_menu()
            else:
                self.teacher_menu()
                raise ValueError("please enter only 0 to back")
        elif number == 0 :
            self.run()
        else:
            self.run()
            raise ValueError("enter a number in range (1 , 2)")


    def run(self ):
        self.show_main_menu()
        number = int(input("Enter a number : "))
        if number == 1 :
            self.student_menu()
        elif number == 2 :
            self.course_menu()
        elif number == 3 :
            self.teacher_menu()
        elif number == 0 :
            return
        else:
            self.run()
            raise ValueError("enter a number in range (1 , 3)")
            
        


a = CLI()
a.run()

