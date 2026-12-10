# forms.py
# the forms users fill in, and the rules (validators) that check what they type

from flask_wtf import FlaskForm
from wtforms import PasswordField, SelectField, StringField, SubmitField
from wtforms.validators import DataRequired, Email, EqualTo, Length

# departments people can choose from when they register
DEPARTMENTS = [
    ("", "Select department..."),
    ("Applications Management", "Applications Management"),
    ("Cloud & Infrastructure", "Cloud & Infrastructure"),
    ("Cyber Security", "Cyber Security"),
    ("Data & AI", "Data & AI"),
    ("Digital Delivery", "Digital Delivery"),
    ("Service Desk", "Service Desk"),
]


# sign-up form - each line is one box on the page
class RegistrationForm(FlaskForm):
    # DataRequired = can't be left empty, Length = min/max number of characters
    full_name = StringField("Full name", validators=[DataRequired(), Length(min=2, max=100)])

    # Email() checks it looks like a real email address
    email = StringField("Work email", validators=[DataRequired(), Email()])

    job_title = StringField("Job title", validators=[DataRequired(), Length(min=2, max=100)])
    department = SelectField("Department", choices=DEPARTMENTS, validators=[DataRequired()])

    password = PasswordField("Password", validators=[
        DataRequired(),
        Length(min=8, message="Password must be at least 8 characters."),
    ])

    # EqualTo checks both password boxes match
    confirm_password = PasswordField("Confirm password", validators=[
        DataRequired(),
        EqualTo("password", message="Passwords must match."),
    ])

    submit = SubmitField("Create account")