"""
Application Entry Point
This file is used to run the Flask development server.
For production, use Gunicorn instead.
"""
from app import create_app
from app.config import Config

# Create the Flask app using the factory function
app = create_app(Config)

if __name__ == '__main__':
    # Run the development server
    # In production, use: gunicorn -w 4 -b 0.0.0.0:5000 run:app
    app.run(debug=True, host='0.0.0.0', port=5000)

