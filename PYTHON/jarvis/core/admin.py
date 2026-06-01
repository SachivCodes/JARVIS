from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Timetable, Attendance, Expense, Exam, Reminder, ConversationLog

admin.site.register(Timetable)
admin.site.register(Attendance)
admin.site.register(Expense)
admin.site.register(Exam)
admin.site.register(Reminder)
admin.site.register(ConversationLog)
