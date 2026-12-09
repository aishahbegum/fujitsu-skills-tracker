# models.py
# this file sets up the database tables for the skills tracker.
# each class is one table, and each line inside it is a column.

from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import date, timedelta

# db is the connection to the database - every table uses it
db = SQLAlchemy()


# skills table - the list of skills people can pick from (e.g. Python, AWS)
class Skill(db.Model):
    # id gives each skill its own number (1,2,3...) so we can tell them apart
    id = db.Column(db.Integer, primary_key=True)

    # name of the skill - text, max 80 chars
    name = db.Column(db.String(80))

    # what group the skill belongs to, e.g. "Cloud" or "Development"
    category = db.Column(db.String(40))


# user table - one row for each employee who signs up
class User(UserMixin, db.Model):
    # each user gets their own number
    id = db.Column(db.Integer, primary_key=True)

    # nullable=False means this field can't be left empty
    full_name = db.Column(db.String(100), nullable=False)

    # unique=True stops two people signing up with the same email
    email = db.Column(db.String(120), unique=True, nullable=False)

    # the password is stored scrambled (hashed), never as the real password
    password_hash = db.Column(db.String(255), nullable=False)

    job_title = db.Column(db.String(100), nullable=False)
    department = db.Column(db.String(60), nullable=False)

    # everyone starts as an "employee" - admins are set separately
    role = db.Column(db.String(20), default="employee")

    # links to this user's skills and certificates
    # cascade means if a user is deleted, their skills and certificates are deleted too
    skills = db.relationship("UserSkill", backref="user", cascade="all, delete")
    certifications = db.relationship("Certification", backref="user", cascade="all, delete")

    def set_password(self, password):
        # scramble the password before saving it
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        # compare a typed password with the scrambled one - gives True or False
        return check_password_hash(self.password_hash, password)


# user_skills table - links a user to a skill and stores how good they are at it
class UserSkill(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    # foreign keys - which user, and which skill
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    skill_id = db.Column(db.Integer, db.ForeignKey("skill.id"), nullable=False)

    # level from 1 (awareness) to 5 (expert)
    proficiency = db.Column(db.Integer, nullable=False)
    years_experience = db.Column(db.Float, default=0)

    # lets us use user_skill.skill.name to get the skill's name
    skill = db.relationship("Skill")
    

# certifications table - each user's professional certificates
class Certification(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    # foreign key - which user owns this certificate
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)

    name = db.Column(db.String(120), nullable=False)
    issuer = db.Column(db.String(80), nullable=False)
    issue_date = db.Column(db.Date, nullable=False)

    # left empty if the certificate never expires
    expiry_date = db.Column(db.Date)

    def status(self):
        # work out the status from today's date, so it's never out of date
        today = date.today()

        if self.expiry_date is None:
            return "No expiry"
        if self.expiry_date < today:
            return "Expired"
        if self.expiry_date <= today + timedelta(days=60):
            return "Expiring soon"
        return "Valid"