"""
REST API Development Task
=========================

This module initializes a Flask web application, configures the necessary
extensions, and registers our blueprints. This API serves as the backend
for a fictional e-commerce platform handling Users and Products.

Author: Justry Intern
Date: 2026-07-05
"""

import os
import logging
from flask import Flask, jsonify, request
from werkzeug.exceptions import HTTPException

# Initialize Logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(name)s: %(message)s'
)
logger = logging.getLogger(__name__)

def create_app(test_config=None) -> Flask:
    """
    Application Factory to create and configure the Flask app.
    
    :param test_config: Configuration dictionary for testing.
    :return: An initialized Flask application instance.
    """
    app = Flask(__name__, instance_relative_config=True)
    
    # Default configuration
    app.config.from_mapping(
        SECRET_KEY=os.environ.get('SECRET_KEY', 'dev_secret_key_12345'),
        DATABASE=os.path.join(app.instance_path, 'ecommerce.sqlite'),
        JSON_SORT_KEYS=False
    )
    
    if test_config is None:
        # Load the instance config, if it exists, when not testing
        app.config.from_pyfile('config.py', silent=True)
    else:
        # Load the test config if passed in
        app.config.from_mapping(test_config)
        
    # Ensure the instance folder exists
    try:
        os.makedirs(app.instance_path)
    except OSError:
        pass

    # Basic root endpoint
    @app.route('/', methods=['GET'])
    def index():
        """Root endpoint returning API status."""
        logger.info("Root endpoint accessed.")
        return jsonify({
            "status": "online",
            "message": "Welcome to the E-Commerce REST API - Justry Internship",
            "version": "1.0.0"
        }), 200

    # Global error handlers
    @app.errorhandler(Exception)
    def handle_exception(e):
        """Return JSON instead of HTML for HTTP errors."""
        # Pass through HTTP errors
        if isinstance(e, HTTPException):
            return jsonify(error=str(e.description), code=e.code), e.code
            
        # Log unexpected errors
        logger.exception("An unhandled exception occurred.")
        return jsonify(error="Internal Server Error", code=500), 500

    @app.before_request
    def log_request_info():
        """Log incoming request data."""
        logger.info(f"Incoming Request: {request.method} {request.url}")
        
    @app.after_request
    def log_response_info(response):
        """Log outgoing response context."""
        logger.info(f"Outgoing Response: {response.status}")
        return response

    # Register Blueprints from routes.py
    from routes import api_bp
    app.register_blueprint(api_bp, url_prefix='/api/v1')
    
    logger.info("Flask application initialized successfully.")
    
    return app

if __name__ == '__main__':
    # Run the application in debug mode for development
    app = create_app()
    port = int(os.environ.get("PORT", 5000))
    # It is recommended to use Gunicorn or uWSGI for production rather than this dev server.
    app.run(host='0.0.0.0', port=port, debug=True)
