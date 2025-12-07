from marshmallow import Schema, fields, validate, ValidationError

class SignUpSchema(Schema):
    name = fields.Str(required=True, validate=validate.Length(min=3))
    email = fields.Email(required=True)
    # age = fields.Int(required=True, validate=lambda x: 1 <= x <= 120)
    # mobile = fields.Str(required=True, validate=validate.Regexp(r'^[0-9]{10}$'))
    password = fields.Str(required=True, validate=validate.Length(min=6))
