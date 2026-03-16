from django.shortcuts import render
from django.core.mail import send_mail
from django.conf import settings
from .forms import SmsForm
from django.http import HttpResponse
from .utils import generate_otp_code


def send_sms(request):
    if request.method == 'POST':
        form = SmsForm(request.POST)
        if form.is_valid():

            code = generate_otp_code()

            send_mail(
                subject=form.cleaned_data['subject'],
                message=f"{form.cleaned_data['message']}\nOTP: {code}",
                from_email=settings.EMAIL_HOST_USER,
                recipient_list=[form.cleaned_data['mail_to']]
            )

            return HttpResponse(f'Email sent! {form.cleaned_data["mail_to"]}')

    else:
        form = SmsForm()

    return render(request, 'send_sms.html', {'form': form})
