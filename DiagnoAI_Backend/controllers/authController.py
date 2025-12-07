from flask import request, jsonify
from marshmallow import ValidationError
from Schema import UserSignupSchema
from services.authService import AuthService

class AuthController:

    @staticmethod
    def signUp():
        try:
            data = UserSignupSchema().load(request.json)
        except ValidationError as err:
            return jsonify({"errors": err.messages}), 400
        
        return AuthService.signup(data)
        
