from .models import *
from django.http import JsonResponse
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth import update_session_auth_hash
from django.shortcuts import render , redirect
from django.shortcuts import get_object_or_404

# Create your views here.
def index(request):
    notices = Notice.objects.all().order_by('-id')
    return render(request, 'index.html', locals())

def notice_details(request , notice_id):
    notice = get_object_or_404(Notice, id=notice_id)
    return render(request, 'notice_details.html', locals())

def admin_login(request):
    if request.user.is_authenticated:
        return redirect('admin_dashboard')
    error = None
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None and user.is_superuser:
            login(request, user)
            return redirect('admin_dashboard')
        else:
            error = 'Invalid credentials or not an admin user'
    return render(request, 'admin_login.html',locals())

def admin_dashboard(request):
    if not request.user.is_authenticated:
        return redirect('admin-login')
    Student_count = Student.objects.count()
    Subject_count = Subject.objects.count()
    Class_count = Class.objects.count()
    Result_count = Result.objects.values('student').distinct().count()
    return render(request, 'admin_dashboard.html',locals())

def admin_logout(request):
    logout(request)
    messages.success(request, "Logged out successfully")
    return redirect('admin-login')

@login_required
def create_classes(request):
    if request.method == 'POST':
        try:
            class_name = request.POST.get('classname')
            class_numeric = request.POST.get('classnamenumeric')
            section = request.POST.get('section')
            Class.objects.create(
                class_name=class_name,
                class_numeric=class_numeric,
                section=section
            )
            messages.success(request, "Class created successfully")
            return redirect('create_classes')
        except Exception as e:
            messages.error(request, f"Some thing went wrong: {str(e)}")
            return redirect('create_classes')
    return render(request, 'create_classes.html')

@login_required
def manage_classes(request):
    classes = Class.objects.all()
    if request.GET.get('delete'):
        try:
            class_id = request.GET.get('delete')
            class_obj = get_object_or_404(Class, id=class_id)
            class_obj.delete()
            messages.success(request, "Class deleted successfully")
        except Exception as e:
            messages.error(request, f"Some thing went wrong: {str(e)}")
            return redirect('manage_classes')
    return render(request, 'manage_classes.html',locals())

@login_required
def edit_class(request , class_id):
    class_obj = get_object_or_404(Class, id=class_id)
    if request.method == 'POST':
        class_name = request.POST.get('classname')
        class_numeric = request.POST.get('classnamenumeric')
        section = request.POST.get('section')
        try:
        # This is the Udation logic part
            class_obj.class_name = class_name
            class_obj.class_numeric = class_numeric
            class_obj.section = section
        # End of the updation logic part
            class_obj.save()
            messages.success(request, "Class Update successfully")
            return redirect('manage_classes')
        except Exception as e:
            messages.error(request, f"Some thing went wrong: {str(e)}")
            return redirect('manage_classes')
    return render(request, 'edit_class.html',locals())

@login_required
def create_subject(request):
    if request.method == 'POST':
        try:
            subject_name = request.POST.get('subjectname')
            subject_code = request.POST.get('subjectcode')
            Subject.objects.create(
                subject_name=subject_name,
                subject_code=subject_code,
            )
            messages.success(request, "Subject created successfully")
            # return redirect('create_subject')
        except Exception as e:
            messages.error(request, f"Some thing went wrong: {str(e)}")
        return redirect('create_subject')
    return render(request, 'create_subject.html')

@login_required
def manage_subject(request):
    subjects = Subject.objects.all()
    if request.GET.get('delete'):
        try:
            subject_id = request.GET.get('delete')
            subject_obj = get_object_or_404(Subject, id=subject_id)
            subject_obj.delete()
            messages.success(request, "Subject deleted successfully")
        except Exception as e:
            messages.error(request, f"Some thing went wrong: {str(e)}")
        return redirect('manage_subject')
    return render(request, 'manage_subject.html',locals())

@login_required
def edit_subject(request , subject_id):
    subject_obj = get_object_or_404(Subject, id=subject_id)
    if request.method == 'POST':
        subject_name = request.POST.get('subjectname')
        subject_code = request.POST.get('subjectcode')
        try:
        # This is the Udation logic part
            subject_obj.subject_name = subject_name
            subject_obj.subject_code = subject_code
        # End of the updation logic part
            subject_obj.save()
            messages.success(request, "Subject Update Successfully")
        except Exception as e:
            messages.error(request, f"Some thing went wrong: {str(e)}")
        return redirect('manage_subject')
    return render(request, 'edit_subject.html',locals())


@login_required
def add_subject_combination(request):
    classes = Class.objects.all()
    subjects = Subject.objects.all()
    if request.method == 'POST':
        try:
            class_id = request.POST.get('class')
            subject_id = request.POST.get('subject')
            SubjectCombination.objects.create(
                student_class_id=class_id,
                subject_id=subject_id,
                status=1
            )
            messages.success(request, "Subject Combination added successfully")
        except Exception as e:
            messages.error(request, f"Some thing went wrong: {str(e)}")
        return redirect('add_subject_combination')
    return render(request, 'add_subject_combination.html', locals())


@login_required
def manage_subject_combination(request):
    combinations = SubjectCombination.objects.all()
    # for activation function of subject combination.
    a_id = request.GET.get('a_id')
    if request.GET.get('a_id'):
        try:
            SubjectCombination.objects.filter(id =a_id).update(status=1)
            messages.success(request, "Subject Combination activated successfully")
        except Exception as e:
            messages.error(request, f"Some thing went wrong: {str(e)}")
        return redirect('manage_subject_combination')
    # for deactivation function of subject combination
    d_id = request.GET.get('d_id')
    if request.GET.get('d_id'):
        try:
            SubjectCombination.objects.filter(id =d_id).update(status=0)
            messages.success(request, "Subject Combination deactivated successfully")
        except Exception as e:
            messages.error(request, f"Some thing went wrong: {str(e)}")
        return redirect('manage_subject_combination')
    return render(request, 'manage_subject_combination.html',locals())

@login_required
def add_student(request):
    classes = Class.objects.all()
    if request.method == 'POST':
        try:
            name = request.POST.get('fullname')
            roll_id = request.POST.get('rollid')
            email = request.POST.get('emailid')
            gender = request.POST.get('gender')
            dob = request.POST.get('dob')
            class_id = request.POST.get('class')
            Student.objects.create(
                name=name,
                roll_id=roll_id,
                email=email,
                gender=gender,
                dob=dob,
                student_class_id=class_id
            )
            messages.success(request, "Student Information added successfully")
        except Exception as e:
            messages.error(request, f"Some thing went wrong: {str(e)}")
        return redirect('add_student')
    return render(request, 'add_student.html', locals())  

@login_required
def manage_students(request):
    students = Student.objects.all()
    
    return render(request, 'manage_students.html',locals())    

@login_required
def edit_student(request , student_id):
    student_obj = get_object_or_404(Student, id=student_id)
    if request.method == 'POST':
        try:
            student_obj.name = request.POST.get('fullname')
            student_obj.roll_id = request.POST.get('rollid')
            student_obj.email = request.POST.get('emailid')
            student_obj.gender = request.POST.get('gender')
            student_obj.dob = request.POST.get('dob')
            student_obj.status = request.POST.get('status')
            student_obj.save()
            messages.success(request, "Student Updated Successfully")
        except Exception as e:
            messages.error(request, f"Some thing went wrong: {str(e)}")
        return redirect('manage_students')
    return render(request, 'edit_student.html',locals())    

@login_required
def add_notice(request):
    if request.method == 'POST':
        try:
            title = request.POST.get('title')
            description = request.POST.get('description')
            Notice.objects.create(
                title=title,
                description=description,
            )
            messages.success(request, "Notice added successfully")
        except Exception as e:
            messages.error(request, f"Some thing went wrong: {str(e)}")
        return redirect('add_notice')
    return render(request, 'add_notice.html')  

@login_required
def manage_notice(request):
    notices = Notice.objects.all()
    if request.GET.get('delete'):
        try:
            notice_id = request.GET.get('delete')
            notice_obj = get_object_or_404(Notice, id=notice_id)
            notice_obj.delete()
            messages.success(request, "Notice deleted successfully")
        except Exception as e:
            messages.error(request, f"Some thing went wrong: {str(e)}")
        return redirect('manage_notice')
    return render(request, 'manage_notice.html',locals())


@login_required
def add_result(request):
    classes = Class.objects.all()
    if request.method == 'POST':
        try:
            class_id = request.POST.get('class')
            student_id = request.POST.get('studentid')
            marks_data = {key.split('_')[1]:value for key, value in request.POST.items() if key.startswith('marks_') }
            for subject_id, marks in marks_data.items():
                Result.objects.create(
                    student_id=student_id,
                    student_class_id=class_id,
                    subject_id=subject_id,
                    marks=marks
                )
            messages.success(request, "Student Result added successfully")
            return redirect('add_result')
        except Exception as e:
            messages.error(request, f"Some thing went wrong: {str(e)}")
        return redirect('add_result')
    return render(request, 'add_result.html', locals())  

@login_required
def get_students_subjects(request):
    class_id = request.GET.get('class_id')
    if class_id:
        students = list(Student.objects.filter(student_class_id=class_id).values('id', 'name', 'roll_id'))
        subjects_combinations = SubjectCombination.objects.filter(student_class_id=class_id, status = 1).select_related('subject')
        subjects = [{'id': sc.subject.id, 'name': sc.subject.subject_name} for sc in subjects_combinations]
        return JsonResponse({'students': students, 'subjects': subjects})
    return JsonResponse({'students': [], 'subjects': []})    

@login_required
def manage_result(request):
    results = Result.objects.select_related('student','student_class','subject').all()
    students = {}
    for res in results:
        stu_id = res.student.id
        if stu_id not in students:
            students[stu_id] = {
                'student': res.student,
                'reg_date': res.student.reg_date,
                'class': res.student_class,
                'status': res.student.status,
            }
    return render(request, 'manage_result.html',{'results': students.values()})


@login_required
def edit_result(request, stid):
    student = get_object_or_404(Student, id=stid)
    results = Result.objects.filter(student = student)
    if request.method == 'POST':
        ids = request.POST.getlist('id[]')
        marks = request.POST.getlist('marks[]')

        for i in range(len(ids)):
            result_obj = get_object_or_404(Result, id=ids[i])
            result_obj.marks = marks[i]
            result_obj.save()
        messages.success(request, "Result updated successfully")    
        # return redirect('edit_result', stid=student.id)
        return redirect('manage_result')

    return render(request, 'edit_result.html', locals())


@login_required
def change_password(request):
    if request.method == 'POST':
        old_password = request.POST.get('old_password')
        new_password = request.POST.get('new_password')
        confirm_password = request.POST.get('confirm_password')
        if new_password != confirm_password:
            messages.error(request, "New password and confirm password do not match")
            return redirect('change_password')
        user = authenticate(username=request.user.username, password=old_password)
        
        if user:
            user.set_password(new_password)
            user.save()    
            update_session_auth_hash(request, user)
            messages.success(request, "Password changed successfully")
            return redirect('change_password')
        else:
            messages.error(request, "Old password is incorrect")
            return redirect('change_password') 
    return render(request, 'change_password.html')

def search_result(request):
    classes = Class.objects.all()
    return render(request, 'search_result.html', locals())

def check_result(request):
    if request.method == 'POST':
        rollid = request.POST['rollid']
        class_id = request.POST['class']
        try:
            student = Student.objects.get(roll_id=rollid, student_class_id=class_id)
            results = Result.objects.filter(student=student)    
            total_marks = sum([r.marks for r in results])
            subject_count = results.count()
            max_total = subject_count * 100
            percentage = (total_marks / max_total) * 100 if max_total > 0 else 0
            percentage = round(percentage, 2)
            return render(request, 'result_page.html', locals())    

        except Exception as e:
            messages.error(request, "No result found for the given Roll ID and Class")
            return redirect('search_result')