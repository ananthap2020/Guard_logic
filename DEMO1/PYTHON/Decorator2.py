# Step 1: Define a decorator for checking if the user is logged in
user_logged_in = False # A simple flag for the user's status

def check_auth(func):
    def wrapper():
        if user_logged_in:
            func()
        else:
            print("Unauthorized: Please log in first.")
    return wrapper

# Step 2: Apply the decorator to a function
@check_auth
def view_profile():
    print("This is your profile.")

# Step 3: Use the decorated function
view_profile()
