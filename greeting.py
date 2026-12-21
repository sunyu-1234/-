def greet(name):
    """Return a greeting message for the given name."""
    if not name:
        raise ValueError("name must not be empty")
    return f"Hello, {name}!"
