from werkzeug.security import generate_password_hash, check_password_hash

def GenPassHash(password):
    return generate_password_hash(password)

def CheckPassHash(password):
    return check_password_hash(password)