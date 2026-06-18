from flask import Flask

from routes.auth import auth_bp
from routes.transactions import transaction_bp

app=Flask(__name__)
app.secret_key="expense_tracker_secret"

app.register_blueprint(auth_bp)
app.register_blueprint(transaction_bp)

if __name__ == "__main__":
    app.run(debug=True)