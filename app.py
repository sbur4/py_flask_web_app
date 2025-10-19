# app.py

# 1. Import the Flask class
from flask import Flask

# 2. Create an instance of the Flask class
# __name__ tells Flask where to look for resources like templates and static files.
app = Flask(__name__)

# 3. Define a Route
# The @app.route('/') decorator maps the root URL ('/') to the
# function immediately below it.
@app.route('/')
def home_page():
    """This function is called when a user visits the root URL."""
    return "<h1>Hello from Flask!</h1><p>This is a micro web framework written in Python.</p>"

# 4. Run the application
if __name__ == '__main__':
    # debug=True allows the server to automatically reload when you make code changes
    # and provides helpful debugging information.
    app.run(debug=True)