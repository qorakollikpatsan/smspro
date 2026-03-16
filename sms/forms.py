from django import forms

class SmsForm(forms.Form):
    subject = forms.CharField(max_length=200)
    message = forms.CharField(widget=forms.Textarea)
    mail_to = forms.EmailField()