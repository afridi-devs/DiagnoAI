from flask import request, jsonify
from marshmallow import ValidationError
from DiagnoAI_Backend.Schema import UserSchema
from services.authService import AuthService

class AuthController:

    @staticmethod
    def signUp():
        try:
            data = UserSchema().load(request.json)
        except ValidationError as err:
            return jsonify({"errors": err.messages}), 400
        
        return AuthService.signup(data)
        
