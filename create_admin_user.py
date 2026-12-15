"""Create or promote an admin user. Asks for the email and password."""
import getpass

from app import create_app
from extensions import db
from models import User

email = input("Admin email: ").strip()
password = getpass.getpass("Admin password: ")
name = input("Admin name [Admin User]: ").strip() or "Admin User"

if not email or not password:
    raise SystemExit("Email and password are required.")

app = create_app()

with app.app_context():
    user = User.query.filter_by(email=email).first()
    if user:
        user.is_admin = True
        db.session.commit()
        print(f"User {email} has been promoted to admin")
    else:
        user = User(
            email=email,
            name=name,
            is_admin=True,
            preferred_language="en",
        )
        user.set_password(password)
        db.session.add(user)
        db.session.commit()
        print(f"Admin user created for {email}")

    user = User.query.filter_by(email=email).first()
    if user and user.is_admin:
        print(f"Verified: {email} is an admin user")
    else:
        raise SystemExit(f"Failed to create or promote {email}")
