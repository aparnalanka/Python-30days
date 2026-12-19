print("Day07 Coding (Part b) ")
print('-'*50)
print("Name cleaning functions\n")

def clean_words(text):
    cleaned_text=text.lower().replace("-"," ").split()
    return cleaned_text

def to_snake_case(text):
    lower_text = clean_words(text)
    final_text = "_".join(lower_text)
    return final_text

def to_title(text):
    title_case = text.replace("_"," ").split()
    final_text = " ".join(title_case).title()
    return final_text

def to_username(text):
    format_text = clean_words(text)
    final_text = ".".join(format_text)
    return final_text

assert to_snake_case("  Login Test - Valid User  ") == "login_test_valid_user"
assert to_snake_case("A  --  B") == "a_b"
assert to_snake_case("") == "" 
assert to_snake_case("Mary-Jane") == "mary_jane" 

assert to_title("login_test_valid_user") == "Login Test Valid User"
assert to_title("a_b") == "A B"
assert to_title("test__double") == "Test Double"
assert to_title("") == ""
assert to_title("LOGIN_TEST") == "Login Test"

assert to_username("  Login Test - Valid User  ") == "login.test.valid.user"
assert to_username("A  --  B") == "a.b"
assert to_username("") == ""
assert to_username(" ") == ""

print("all tests passed")