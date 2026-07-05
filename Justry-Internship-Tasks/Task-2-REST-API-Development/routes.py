"""
API Routes Module
=================

Defines the endpoints and logic for the e-commerce REST API.
This module uses a Flask Blueprint to encapsulate API routes.
In a real application, data storage would be handled by an ORM (e.g., SQLAlchemy),
but for the scope of this mock API, volatile in-memory dictionaries are used.
"""

import uuid
from datetime import datetime
from flask import Blueprint, jsonify, request, abort

api_bp = Blueprint('api', __name__)

# Temporary In-Memory 'Databases'
_users = {}
_products = {}

# --- Custom Helpers & Decorators ---

def validate_json_payload(*required_fields):
    """
    Helper function to validate incoming JSON payload against required fields.
    Returns the parsed JSON data, or aborts the request with 400.
    """
    if not request.is_json:
        abort(400, description="Request payload must be JSON.")
        
    data = request.get_json()
    if not data:
        abort(400, description="Payload cannot be empty.")
        
    missing = [f for f in required_fields if f not in data]
    if missing:
        abort(400, description=f"Missing required fields: {', '.join(missing)}")
        
    return data

# --- PRODUCTS ENDPOINTS ---

@api_bp.route('/products', methods=['GET'])
def get_products():
    """
    Fetch all products. Supports optional 'category' query parameter.
    """
    category = request.args.get('category')
    
    if category:
        filtered = {k: v for k, v in _products.items() if v['category'].lower() == category.lower()}
        return jsonify({"data": list(filtered.values()), "count": len(filtered)}), 200
        
    return jsonify({"data": list(_products.values()), "count": len(_products)}), 200

@api_bp.route('/products/<product_id>', methods=['GET'])
def get_product_by_id(product_id: str):
    """Fetch a single product by its unique ID."""
    if product_id not in _products:
        abort(404, description=f"Product {product_id} not found.")
        
    return jsonify({"data": _products[product_id]}), 200

@api_bp.route('/products', methods=['POST'])
def create_product():
    """Create a new product."""
    data = validate_json_payload('name', 'price', 'category')
    
    # Optional field logic
    stock = data.get('stock_count', 0)
    
    new_id = str(uuid.uuid4())
    product = {
        "id": new_id,
        "name": data['name'],
        "price": float(data['price']),
        "category": data['category'],
        "stock_count": int(stock),
        "created_at": datetime.utcnow().isoformat()
    }
    
    _products[new_id] = product
    return jsonify({"message": "Product created successfully", "data": product}), 201

@api_bp.route('/products/<product_id>', methods=['PUT'])
def update_product(product_id: str):
    """Update an existing product."""
    if product_id not in _products:
        abort(404, description="Product not found.")
        
    data = validate_json_payload()
    
    # Partial updates are allowed
    product = _products[product_id]
    product['name'] = data.get('name', product['name'])
    
    if 'price' in data:
        product['price'] = float(data['price'])
    if 'category' in data:
        product['category'] = data['category']
    if 'stock_count' in data:
        product['stock_count'] = int(data['stock_count'])
        
    product['updated_at'] = datetime.utcnow().isoformat()
    _products[product_id] = product
    
    return jsonify({"message": "Product updated", "data": product}), 200

@api_bp.route('/products/<product_id>', methods=['DELETE'])
def delete_product(product_id: str):
    """Delete a product."""
    if product_id not in _products:
        abort(404, description="Product not found.")
        
    del _products[product_id]
    return jsonify({"message": f"Product {product_id} deleted."}), 200


# --- USERS ENDPOINTS ---

@api_bp.route('/users', methods=['GET'])
def get_users():
    """Fetch all registered users."""
    # Omit sensitive fields like password before sending
    safe_users = []
    for user in _users.values():
        safe_user = {k: v for k, v in user.items() if k != 'password'}
        safe_users.append(safe_user)
        
    return jsonify({"data": safe_users, "count": len(safe_users)}), 200

@api_bp.route('/users', methods=['POST'])
def create_user():
    """Register a new user in the system."""
    data = validate_json_payload('username', 'email', 'password')
    
    # Basic Duplicate Check
    for u in _users.values():
        if u['email'] == data['email']:
            abort(409, description="Email already exists.")
            
    # Mocking password hashing
    hashed_pw = f"hash_{data['password']}_salt"
    
    new_id = str(uuid.uuid4())
    user = {
        "id": new_id,
        "username": data['username'],
        "email": data['email'],
        "password": hashed_pw, # MOCK HASH
        "role": data.get('role', 'customer'),
        "created_at": datetime.utcnow().isoformat()
    }
    
    _users[new_id] = user
    
    # Return without password
    safe_user = {k: v for k, v in user.items() if k != 'password'}
    return jsonify({"message": "User registered successfully", "data": safe_user}), 201
