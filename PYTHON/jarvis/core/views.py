from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Timetable, Attendance, Expense, Exam, Reminder, ConversationLog
from datetime import date, timedelta
from groq import Groq
from dotenv import load_dotenv
import json
import os

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def build_context():
    timetable = list(Timetable.objects.all().values())
    expenses = list(Expense.objects.all().values())
    exams = list(Exam.objects.all().values())
    attendance = list(Attendance.objects.all().values())
    return f"""You are JARVIS, a personal assistant for a college student named Sachiv.
You know everything about his life. Here is his current data:

TIMETABLE: {timetable}
EXPENSES: {expenses}
EXAMS: {exams}
ATTENDANCE: {attendance}

Answer naturally and conversationally like a smart personal assistant.
Keep responses short, clear and friendly. Always be specific using his actual data."""

@csrf_exempt
def jarvis(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        user_input = data.get('input', '')
        device = data.get('device', 'laptop')

        context = build_context()

        chat = client.chat.completions.create(
            model="llama3-8b-8192",
            messages=[
                {"role": "system", "content": context},
                {"role": "user", "content": user_input}
            ]
        )

        response_text = chat.choices[0].message.content

        ConversationLog.objects.create(
            input_text=user_input,
            response_text=response_text,
            device=device
        )

        return JsonResponse({'response': response_text})

    return JsonResponse({'error': 'POST request required'})


def get_attendance(request):
    records = Attendance.objects.all().values()
    return JsonResponse(list(records), safe=False)


def get_expenses(request):
    records = Expense.objects.all().values()
    return JsonResponse(list(records), safe=False)


def get_tomorrow(request):
    tomorrow = (date.today() + timedelta(days=1)).strftime('%A').upper()
    classes = Timetable.objects.filter(day=tomorrow).values()
    return JsonResponse(list(classes), safe=False)


def get_exams(request):
    records = Exam.objects.all().values()
    return JsonResponse(list(records), safe=False)

def dashboard(request):
    return render(request, 'dashboard.html')