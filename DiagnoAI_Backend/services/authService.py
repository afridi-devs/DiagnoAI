from models.userModel import UserModel

class AuthService:

    @staticmethod
    def signup(data):
        signUpData = data

        UserModel.find_by_email(data['email'])