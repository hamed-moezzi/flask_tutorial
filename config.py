import os

SECRET_KEY = os.environ.get(
        "SECRET_KEY",
        "dev-secret-key"
        )

DATABASE = "blog.db"
