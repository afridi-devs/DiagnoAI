from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from flask_cors import CORS
from config.database import getDB
from dotenv import load_dotenv
import os
from controllers.authController import AuthController

load_dotenv()

#Creating blueprint for /auth route for api
auth_bp = Blueprint("auth", __name__)
CORS(auth_bp, resources={r"/auth/*": {"origins": "http://localhost:5173"}})

#Get the Database and FileStorage
DataBase,FilesStorage = getDB()

@auth_bp.route("/signup", methods = ["POST"])
def signUp():
    return AuthController.signUp(request)

