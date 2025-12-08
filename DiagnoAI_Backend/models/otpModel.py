from config.database import getDB
import datetime

class OTPModel:
    collection_name = 'otpVerifications'
    DataBase,FilesStorage = getDB()
    OTP = DataBase[collection_name]

    @staticmethod
    def otp_record_findAndDelete(email):
         otp_record =  OTPModel.OTP.find_one({"email" : email})
         
         if otp_record and otp_record["expiresAt"] < datetime.datetime.utcnow():
            OTPModel.OTP.delete_one({"email" : email})
            return True
         else:
             return False
    
    def otp_insert(data):
        OTPModel.OTP.insert_one(data)
        return True