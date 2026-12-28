import random


def generate_otp(length=4):
    digits = "0123456789"
    otp = ""

    # Loop runs 'length' times to pick one random digit per iteration
    for _ in range(length):
        otp += random.choice(digits)

    return otp


print("Your OTP is:", generate_otp())