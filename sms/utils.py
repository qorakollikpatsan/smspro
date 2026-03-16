from random import randint

def generate_otp_code():
    return randint(111111, 999999)

print(generate_otp_code())