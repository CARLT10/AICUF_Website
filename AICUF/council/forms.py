from django import forms
from .models import EventReport


class EventReportForm(forms.ModelForm):
    class Meta:
        model = EventReport
        fields = ['event_date', 'event_title', 'event_report']
        widgets = {
            'event_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'event_title': forms.TextInput(attrs={'class': 'form-control'}),
            'event_report': forms.Textarea(attrs={
                'class': 'form-control',
                'style': 'width: 95% !important; height: 238px; overflow-y: auto; resize: none;'
            }),
        }
        labels = {
            'event_date': 'Event Date:',
            'event_title': 'Event Title:',
            'event_report': 'Event Report:',
        }



# forms for eventreportlist
from django import forms
from .models import EventReport


class EventReportFilterForm(forms.Form):
    event_title = forms.CharField(required=False, label="Event Title")
    event_date = forms.DateField(required=False, widget=forms.DateInput(attrs={'type': 'date'}))



# forms for budget
class EventBudgetFilterForm(forms.Form):
    month_choices = [(str(i), month) for i, month in enumerate(
        ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"],
        start=1
    )]
   
    event_month = forms.ChoiceField(choices=[('', 'All Months')] + month_choices, required=False, label="Filter by Month")



# forms for attendance

from .models import EventAttendance
class EventAttendanceForm(forms.ModelForm):
    class Meta:
        model = EventAttendance
        fields = ['event_name', 'event_date', 'event_place']


# forms for attendancelist
from .models import Attendee
class AttendeeForm(forms.ModelForm):
    class Meta:
        model = Attendee
        fields = ['register_number', 'name']


# forms for generate_certificate
class CertificateForm(forms.Form):
    participant_name = forms.CharField(max_length=100)
    event_name = forms.CharField(max_length=100)
    date = forms.DateField(widget=forms.DateInput(attrs={'type': 'date'}))
    email = forms.EmailField(required=False)



from .models import ReportTemplate

class ReportTemplateForm(forms.ModelForm):
    date = forms.DateField(
        widget=forms.DateInput(format='%d/%m/%Y', attrs={'type': 'date'}),
        input_formats=['%d/%m/%Y', '%Y-%m-%d']
    )


    class Meta:
        model = ReportTemplate
        fields = '__all__'