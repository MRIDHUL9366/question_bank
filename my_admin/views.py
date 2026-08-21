from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import School, Subject, Question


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
    logout(request)
    messages.success(request, "Logged out successfully!")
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
            return redirect('my_register')

        if User.objects.filter(username=username).exists():
            messages.warning(request, "Username already exists!")
            return redirect('my_register')

        if User.objects.filter(email=email).exists():
            messages.warning(request, "Email already exists!")
            return redirect('my_register')

        User.objects.create_user(
            first_name=first_name,
            email=email,
            username=username,
            password=password,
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
        exam_subject = request.POST.get("exam_subject")
        teacher_name = request.POST.get("teacher_name")
        exam_date = request.POST.get("exam_date")

        two_mark_text = request.POST.get("two_mark_questions", "")
        five_mark_text = request.POST.get("five_mark_questions", "")
        ten_mark_text = request.POST.get("ten_mark_questions", "")

        school, _ = School.objects.get_or_create(school_name=school_name)

        subject = Subject.objects.create(
            school=school,
            teacher_name=teacher_name,
            exam_subject=exam_subject,
            exam_date=exam_date
        )

        def save_questions(text_block, marks):
            if text_block:
                for line in text_block.splitlines():
                    q_text = line.strip()
                    if q_text:
                        Question.objects.create(
                            subject=subject,
                            question_text=q_text,
                            exam_marks=marks
                        )

        save_questions(two_mark_text, 2)
        save_questions(five_mark_text, 5)
        save_questions(ten_mark_text, 10)

        messages.success(request, "Question Bank added successfully!")
        return redirect('view_question_bank')

    return redirect('teacher_dashboard')


def view_question_bank(request):
    subjects = Subject.objects.all().order_by('-id')
    return render(request, 'view_question_bank.html', {'subjects': subjects})


def question_paper_detail(request, subject_id):
    subject = get_object_or_404(Subject, id=subject_id)
    two_mark_questions = Question.objects.filter(subject=subject, exam_marks=2)
    five_mark_questions = Question.objects.filter(subject=subject, exam_marks=5)
    ten_mark_questions = Question.objects.filter(subject=subject, exam_marks=10)

    total_marks = (
        sum(q.exam_marks for q in two_mark_questions) +
        sum(q.exam_marks for q in five_mark_questions) +
        sum(q.exam_marks for q in ten_mark_questions)
    )

    context = {
        'subject': subject,
        'two_mark_questions': two_mark_questions,
        'five_mark_questions': five_mark_questions,
        'ten_mark_questions': ten_mark_questions,
        'total_marks': total_marks,
    }
    return render(request, 'question_paper_detail.html', context)




