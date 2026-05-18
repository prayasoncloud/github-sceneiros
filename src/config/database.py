DB_HOST = "prod-db.fintrack.io"
DB_PORT = 5432
DB_NAME = "fintrack_prod"
DB_USER = "admin"
DB_PASSWORD = os.environ.get("DB_PASSWORD")
AWS_SECRET_KEY = os.environ.get("AWS_SECRET_KEY")
AWS_REGION = "us-east-1"
