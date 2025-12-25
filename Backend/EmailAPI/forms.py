from django import forms

class ReadForm(forms.Form):
    numEmails = forms.IntegerField(
        label="Number of emails",
        required=True,
        widget=forms.NumberInput(attrs={"placeholder": "Enter number of emails to pull"})
    )
    email = forms.EmailField(
        label="Your email",
        required=False,
        widget=forms.EmailInput(attrs={"placeholder": "Enter your email"})
    )
    message = forms.CharField(
        label="Message",
        required=False,
        widget=forms.Textarea(attrs={"placeholder": "Write your message...", "rows": 4})
    )


class SendForm(forms.Form):
    to = forms.ChoiceField(
        required=True,
        choices=(
            ('None', 'None'),
            ('jparra2357@gmail.com', 'jparra2357@gmail.com'),
            ('peujah65@gmail.com', 'peujah65@gmail.com'),
        ),
        label='Available Emails',
        # widget=forms.RadioSelect(attrs={"placeholder": "Choose an email"})
        # widget=forms.CheckboxInput(attrs={"placeholder":"Choose an email"})
    )
    subject = forms.CharField(
        required=True,
        label = "Email subject",
        widget=forms.TextInput(attrs={"placeholder": "Enter the email subject"}),
    )
    content = forms.CharField(
        label="Message",
        required=True,
        widget=forms.Textarea(attrs={"placeholder": "Write your message...", "rows": 4})
    )



class AvailabilityForm(forms.Form):
    startDate = forms.DateField(
        required=True,
        widget=forms.DateInput(
            attrs={
                "type": "date",
                "id": "date-input",
                "class": "date-field",
            }
        ),
        label="Select a start date",
    )
    endDate = forms.DateField(
        required=True,
        widget=forms.DateInput(
            attrs={
                "type": "date",
                "id": "date-input",
                "class": "date-field",
            }
        ),
        label="Select an end date",
    )
    minutes = forms.IntegerField(
        required=True,
        label = "Enter number of minutes meeting will last:",
        widget=forms.NumberInput(attrs={"placeholder": "Number of minutes"})
    )



class ScheduleForm(forms.Form):
    subject = forms.CharField(
        required=True,
        label = "Meeting subject",
        widget=forms.TextInput(attrs={"placeholder": "Enter the meeting subject"}),
    )
    date = forms.DateField(
        required=True,
        widget=forms.DateInput(
            attrs={
                "type": "date",
                "id": "date-input",
                "class": "date-field",
            }
        ),
        label="Select a date",
    )
    time = forms.TimeField(
        required=True,
        label="Enter time to schedule meeting",
        widget=forms.TimeInput(
            attrs={"type": "time"}
        )
    )
    duration = forms.IntegerField(
        required=True,
        label = "Meet duration:",
        widget=forms.NumberInput(attrs={"placeholder": "Number of minutes"})
    )




