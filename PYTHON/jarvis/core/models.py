from django.db import models

class Timetable(models.Model):
    subject = models.CharField(max_length=100)
    day = models.CharField(max_length=20)
    time = models.TimeField()
    room = models.CharField(max_length=50, blank=True)

    def __str__(self):
        return f"{self.subject} - {self.day} at {self.time}"

class Attendance(models.Model):
    subject = models.CharField(max_length=100)
    date = models.DateField()
    present = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.subject} - {self.date}"

class Expense(models.Model):
    amount = models.FloatField()
    category = models.CharField(max_length=50)
    note = models.CharField(max_length=200, blank=True)
    date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.category} - ₹{self.amount}"

class Exam(models.Model):
    subject = models.CharField(max_length=100)
    date = models.DateField()
    topics = models.TextField(blank=True)

    def __str__(self):
        return f"{self.subject} - {self.date}"

class Reminder(models.Model):
    text = models.CharField(max_length=200)
    trigger_time = models.DateTimeField()
    completed = models.BooleanField(default=False)

    def __str__(self):
        return self.text

class ConversationLog(models.Model):
    input_text = models.TextField()
    response_text = models.TextField()
    device = models.CharField(max_length=50, default='laptop')
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.device} - {self.timestamp}"