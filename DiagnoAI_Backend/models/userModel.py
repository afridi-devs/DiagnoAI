from config.database import getDB

class UserModel:
    collection_name = 'users'
    DataBase,FilesStorage = getDB()
    User = DataBase[collection_name]

    @staticmethod
    def find_by_email(email):
        return UserModel.User.find_one({"email": email})
    
    @staticmethod
    def create_user(data):
        return UserModel.User.insert_one(data)