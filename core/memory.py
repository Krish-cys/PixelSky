# core/memory.py

user_preferences = {}

def remember(key: str, value: str):
    """
    Store a user preference in memory.
    Example: remember("favorite_city", "Sulur")
    """
    user_preferences[key] = value

def recall(key: str):
    """
    Retrieve a stored preference.
    Example: recall("favorite_city") -> "Sulur"
    """
    return user_preferences.get(key, None)

def forget(key: str):
    """
    Remove a stored preference.
    """
    if key in user_preferences:
        del user_preferences[key]
        return True
    return False
