from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
from datetime import date, timedelta
import os

app = Flask(__name__)
CORS(app)


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(BASE_DIR, 'users.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False, unique=True)
    email = db.Column(db.String(120), nullable=False)
    contract_end = db.Column(db.Date, nullable=False)  

with app.app_context():
    db.create_all()

# GET /users
@app.route('/users', methods=['GET'])
def get_users():
    users = User.query.order_by(User.contract_end.asc()).all()
    return jsonify([{
        "name": u.name,
        "email": u.email,
        "contract_end": u.contract_end.isoformat()
    } for u in users])

# GET /users/expiring-contracts
@app.route('/users/expiring-contracts', methods=['GET'])
def expiring_contracts():
    today = date.today()
    within_30 = today + timedelta(days=30)
    users = (User.query
             .filter(User.contract_end.between(today, within_30))
             .order_by(User.contract_end.asc())
             .all())
    return jsonify([{
        "name": u.name,
        "email": u.email,
        "contract_end": u.contract_end.isoformat()
    } for u in users])

# POST /users
@app.route('/users', methods=['POST'])
def add_user():
    data = request.get_json() or {}

    for f in ('name', 'email', 'contract_end'):
        if f not in data or not str(data[f]).strip():
            return jsonify({"error": f"Missing field: {f}"}), 400
    try:
        d = date.fromisoformat(data['contract_end'])  
    except Exception:
        return jsonify({"error": "contract_end must be YYYY-MM-DD"}), 400
    
    from sqlalchemy import func
    existing_user = User.query.filter(
        func.lower(User.name) == data['name'].strip().lower()
    ).first()
    if existing_user:
        return jsonify({"error": "User with this name already exists"}), 409

    u = User(name=data['name'].strip(),
             email=data['email'].strip(),
             contract_end=d)
    db.session.add(u)
    db.session.commit()
    return jsonify({"message": "User added successfully"}), 201

if __name__ == '__main__':

    app.run(host='0.0.0.0', port=5100)

