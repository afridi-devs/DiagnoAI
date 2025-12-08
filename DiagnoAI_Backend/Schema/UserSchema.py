import datetime

def UserSignUpSchema(data):
    userData = {
        "fullname" : data['fullname'],
        "email" : data['email'],
        "password" : data['hashedPassword'],
        "gender" : "",
        "age" : 0,
        "isVerified" : False,
        "createdDate": datetime.datetime.utcnow(),
        "updatedDate": datetime.datetime.utcnow()
    }

    return userData
    
def OTPSchema(email,otp):
    OTPData = {
        "email": email,
        "otp": otp,
        "createdAt": datetime.datetime.utcnow(),
        "expiresAt": datetime.datetime.utcnow() + datetime.timedelta(minutes=10)
    }

    return OTPData
