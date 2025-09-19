import nox

@nox.session(python="3.12.3")
def run_app(session):
    """Set up virtualenv, install dependencies, and run app.py"""
    
    # Install requirements
    session.install("-r", "requirements.txt")
    
    # Run the app
    session.run(
        "gunicorn", 
        "run:app", 
        "--bind", "0.0.0.0:5000", 
        "--workers", "2", 
        "--access-logfile", "-",  # logs to stdout
        "--error-logfile", "-"  # logs errors to stdout
        )