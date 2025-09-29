from django import forms
from council.models import ReportTemplate

class ReportTemplateForm(forms.ModelForm):
    class Meta:
        model = ReportTemplate
        fields = '__all__'
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'activity_type': forms.Select(attrs={'class': 'form-control'}),
            'staff_achievement': forms.TextInput(attrs={'class': 'form-control'}),
            'venue': forms.TextInput(attrs={'class': 'form-control'}),
            'department': forms.TextInput(attrs={'class': 'form-control'}),
            'date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'time': forms.TimeInput(attrs={'type': 'time', 'class': 'form-control'}),
            'organizers': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'participants': forms.NumberInput(attrs={'class': 'form-control'}),
        }


# forms for event management
from .models import Event

class EventForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = ['title', 'description', 'photo']


# forms for council memebr management
from .models import CouncilMember

class CouncilMemberForm(forms.ModelForm):
    class Meta:
        model = CouncilMember
        fields = ['name', 'role', 'photo']


# forms for coordinators management
from .models import Coordinator

class CoordinatorForm(forms.ModelForm):
    class Meta:
        model = Coordinator
        fields = ['name', 'role', 'photo']


# forms for team contact management
from .models import TeamMember
class TeamMemberForm(forms.ModelForm):
    class Meta:
        model = TeamMember
        fields = ['name', 'role', 'photo', 'email', 'phone']



# forms for budget management
from council.models import EventBudget, BudgetItem

class EventBudgetForm(forms.ModelForm):
    class Meta:
        model = EventBudget
        fields = '__all__'

class BudgetItemForm(forms.ModelForm):
    class Meta:
        model = BudgetItem
        fields = ['item_no', 'product', 'quantity', 'amount']