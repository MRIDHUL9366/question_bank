from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import School
from .models import Subject
from .models import Question



def index(request):
    return render(request, 'index.html')




def my_login(request):

    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password
        )
        #user123 -- user login
        # mridhul@123 -- admin

        if user is not None and user.is_superuser:
            login(request, user)
            messages.success(request, "Login successful!")
            return redirect('admin_dashboard')

        elif user is not None:
            login(request, user)
            messages.success(request, "Login successful!")
            return redirect('teacher_dashboard')

        else:
            messages.error(request, "Invalid username or password!")

    return render(request, 'my_login.html')



def my_logout(request):
    return redirect("index")



def register(request):

    if request.method == "POST":
        first_name = request.POST.get("first_name")
        email = request.POST.get("email")
        username = request.POST.get("username")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")

        if password != confirm_password:
            messages.error(request, "Passwords do not match!")
            return redirect('register')

        if User.objects.filter(username=username).exists():
            messages.warning(request, "Username already exists!")
            return redirect('register')

        if User.objects.filter(email=email).exists():
            messages.warning(request, "Email already exists!")
            return redirect('register')

        User.objects.create_user(
            first_name=first_name,
            email=email,
            username=username,
            password=password,
            # is_superuser=True,
        )

        messages.success(request, "Registration successful! Please login.")
        return redirect('my_login')

    return render(request, 'my_register.html')



def admin_dashboard(request):

    return render(request, 'admin_dashboard.html')



def teacher_dashboard(request):

    return render(request, 'teacher_dashboard.html')


def add_question_bank(request):

    if request.method == "POST":

        school_name = request.POST.get("school_name")

        teacher_name = request.POST.get("teacher_name")

        exam_subject = request.POST.get("exam_subject")

        exam_date = request.POST.get("exam_date")

        two_mark_questions = request.POST.get("two_mark_questions")

        five_mark_questions = request.POST.get("five_mark_questions")

        ten_mark_questions = request.POST.get("ten_mark_questions")

        school, created = School.objects.get_or_create(
            school_name=school_name
        )

        subject = Subject.objects.create(
            school=school,
            teacher_name=teacher_name,
            exam_subject=exam_subject,
            exam_date=exam_date
        )

        if two_mark_questions:

            for question in two_mark_questions.splitlines():

                if question.strip():

                    Question.objects.create(
                        subject=subject,
                        question_text=question.strip(),
                        exam_marks=2
                    )

        if five_mark_questions:

            for question in five_mark_questions.splitlines():

                if question.strip():

                    Question.objects.create(
                        subject=subject,
                        question_text=question.strip(),
                        exam_marks=5
                    )

        if ten_mark_questions:

            for question in ten_mark_questions.splitlines():

                if question.strip():

                    Question.objects.create(
                        subject=subject,
                        question_text=question.strip(),
                        exam_marks=10
                    )

        messages.success(request,"Question Bank Saved Successfully")

        return redirect("teacher_dashboard")

    return render(request, "teacher_dashboard.html")



def view_question_bank(request):
    subjects = Subject.objects.select_related('school').prefetch_related('question_set').order_by('-id')
    return render(request, 'view_question_bank.html', {'subjects': subjects})



def question_paper_detail(request, subject_id):
    subject = Subject.objects.select_related('school').get(id=subject_id)
    two_mark_questions = subject.question_set.filter(exam_marks=2)
    five_mark_questions = subject.question_set.filter(exam_marks=5)
    ten_mark_questions = subject.question_set.filter(exam_marks=10)

    # Calculate total marks
    total_marks = (two_mark_questions.count() * 2) + \
                  (five_mark_questions.count() * 5) + \
                  (ten_mark_questions.count() * 10)

    context = {
        'subject': subject,
        'two_mark_questions': two_mark_questions,
        'five_mark_questions': five_mark_questions,
        'ten_mark_questions': ten_mark_questions,
        'total_marks': total_marks,
    }
    return render(request, 'question_paper_detail.html', context)
