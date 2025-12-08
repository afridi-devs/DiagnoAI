from models.userModel import UserModel
from models.otpModel import OTPModel
from DiagnoAI_Backend.Schema import UserSchema
from utils.PasswordHashing import passwordHashing
from utils.OtpSender import OtpSender

from flask import jsonify
import random

class AuthService:

    @staticmethod
    def signup(data):
        signUpData = data
        UserExist = UserModel.find_by_email(signUpData['email']) 

        if UserExist and not UserExist["isVerified"]:
            IsOtpNotExpires = OTPModel.otp_record_findAndDelete(signUpData['email'])
            
            if not IsOtpNotExpires:
                return jsonify({"message": "Email already exists, please verify your email"}), 400
            
        elif UserExist:
            return jsonify({"message": "Email already exists"}), 400
        
        hashedPassword = passwordHashing.GenPassHash(signUpData["password"])
        signUpData["hashedPassword"] = hashedPassword

        userData = UserSchema.UserSignUpSchema(signUpData)
        UserId = UserModel.create_user(userData).inserted_id
        
        otp = str(random.randint(100000 , 999999))
        OTPData = UserSchema.OTPSchema(signUpData['email'],otp)
        IsOtpInserted = OTPModel.otp_insert(OTPData)

        if IsOtpInserted:
            OtpSender.sendOtpByEmail(signUpData['email'],otp)
        
        return jsonify({"message": "Signup successful, OTP sent to email", "UserId": str(UserId)}), 201

        

