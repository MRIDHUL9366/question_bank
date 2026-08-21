from django.db import models


class School(models.Model):
    school_name = models.CharField(max_length=100)

    def __str__(self):
        return self.school_name


class Subject(models.Model):
    school = models.ForeignKey(
        School,
        on_delete=models.CASCADE
    )

    teacher_name = models.CharField(max_length=100)
    exam_subject = models.CharField(max_length=100)
    exam_date = models.DateField()

    def __str__(self):
        return self.exam_subject

    def get_two_mark_questions(self):
        return self.question_set.filter(exam_marks=2)

    def get_five_mark_questions(self):
        return self.question_set.filter(exam_marks=5)

    def get_ten_mark_questions(self):
        return self.question_set.filter(exam_marks=10)



class Question(models.Model):

    MARK_CHOICES = (
        (2, "2 Marks"),
        (5, "5 Marks"),
        (10, "10 Marks"),
    )

    subject = models.ForeignKey(
        Subject,
        on_delete=models.CASCADE
    )

    question_text = models.TextField()

    exam_marks = models.IntegerField(
        choices=MARK_CHOICES
    )

    def __str__(self):
        return self.question_text[:50]