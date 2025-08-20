from django.db import models

# Create models for classes.
class Class(models.Model):
    class_name = models.CharField(max_length=50, unique=True)
    class_numeric = models.IntegerField()
    section = models.CharField(max_length=10) 
    creation_date = models.DateTimeField(auto_now_add=True)
    updation_date = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.class_name} - {self.section}"
    
    # Create models for subjects.
class Subject(models.Model):
    subject_name = models.CharField(max_length=50, unique=True)
    subject_code = models.CharField(max_length=20) 
    creation_date = models.DateTimeField(auto_now_add=True)
    updation_date = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.subject_name} - {self.subject_code}"

    # Create models for Student 
class Student(models.Model):
    GENDER_CHOICES = [
        ('Male', 'Male'),
        ('Female', 'Female'),
    ]

    name = models.CharField(max_length=100)
    roll_id = models.CharField(max_length=30,unique=True) 
    email = models.EmailField(max_length=50, unique=True)
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES)
    dob = models.CharField(max_length=100) 
    student_class = models.ForeignKey(Class, on_delete=models.SET_NULL , null=True)
    reg_date = models.DateTimeField(auto_now_add=True)
    updation_date = models.DateTimeField(auto_now=True)
    status = models.IntegerField(default=1)

    def __str__(self):
        return self.name
    
# create models for Student combination.
class SubjectCombination(models.Model):
    student_class = models.ForeignKey(Class, on_delete=models.SET_NULL , null=True)
    subject = models.ForeignKey(Subject, on_delete=models.SET_NULL , null=True)
    creation_date = models.DateTimeField(auto_now_add=True)
    updation_date = models.DateTimeField(auto_now=True)
    status = models.IntegerField(default=1)

    def __str__(self):
        return f"{self.student_class} - {self.subject}"    
    
# Create models for Student Result.
class Result(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    student_class = models.ForeignKey(Class, on_delete=models.SET_NULL , null=True)
    subject = models.ForeignKey(Subject, on_delete=models.SET_NULL , null=True)
    marks = models.IntegerField()
    declaration_date = models.DateTimeField(auto_now_add=True)
    updation_date = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.student} - {self.subject} - {self.marks}"    
    
# Create models for notice
class Notice(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    posting_date = models.DateTimeField(auto_now_add=True)
    updation_date = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title