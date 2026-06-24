from django.urls import path
from . import views


urlpatterns = [
    path('',views.index,name='index'),
    path('my_login', views.my_login, name='my_login'),
    path('my_logout', views.my_logout, name='my_logout'),
    path('register', views.register, name='my_register'),
    path('admin_dashboard', views.admin_dashboard, name='admin_dashboard'),
    path('teacher_dashboard', views.teacher_dashboard, name='teacher_dashboard'),
    path('add_question_bank',views.add_question_bank,name='add_question_bank'),
    path('view_question_bank', views.view_question_bank, name='view_question_bank'),
    path('question_paper/<int:subject_id>/', views.question_paper_detail, name='question_paper_detail'),
]
