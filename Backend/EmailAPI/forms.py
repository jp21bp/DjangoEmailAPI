from django import forms

class ReadForm(forms.Form):
    numEmails = forms.IntegerField(
        required=True,
        label="Number of emails",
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
