from django.db import models

# Create your models here.
class EventReport(models.Model):
    event_date = models.DateField()
    event_title = models.CharField(max_length=255)
    event_report = models.TextField(blank=True,max_length=30000,null=True)


    def __str__(self):
        return self.event_title
    

# model for eventbudget
class EventBudget(models.Model):
    title = models.CharField(max_length=255)
    event_date = models.DateField()
    event_month = models.CharField(max_length=20)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)


    def __str__(self):
        return self.title



# model for budget item
class BudgetItem(models.Model):
    event = models.ForeignKey(EventBudget, on_delete=models.CASCADE, related_name='items')
    item_no = models.PositiveIntegerField()
    product = models.CharField(max_length=255)
    quantity = models.PositiveIntegerField()
    amount = models.DecimalField(max_digits=10, decimal_places=2)


    def __str__(self):
        return f"{self.product} - {self.amount}"

# model for Attendance
class EventAttendance(models.Model):
    event_name = models.CharField(max_length=255)
    event_date = models.DateField()
    event_place = models.CharField(max_length=255)


    def __str__(self):
        return self.event_name

# model for attendancelist
from student.models import StudentRegistration
class Attendee(models.Model):
    event = models.ForeignKey(EventAttendance, related_name="attendees", on_delete=models.CASCADE)
    student = models.ForeignKey(StudentRegistration, on_delete=models.SET_NULL, null=True, blank=True)
    register_number = models.CharField(max_length=50)
    name = models.CharField(max_length=255)


    def __str__(self):
        return self.name
    


class ReportTemplate(models.Model):
    title = models.CharField(max_length=255)
    activity_type = models.CharField(max_length=50, choices=[('Department', 'Department Activity'), ('Association', 'Association Activity')])
    staff_achievement = models.CharField(max_length=255, blank=True, null=True)  # Allows text input instead of checkbox
    venue = models.CharField(max_length=255)
    department = models.CharField(max_length=255)
    date = models.DateField()
    time = models.TimeField()
    organizers = models.TextField()
    participants = models.IntegerField()

    def __str__(self):
        return self.title