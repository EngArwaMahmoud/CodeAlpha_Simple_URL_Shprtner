import string
import random

def generate_short_code(length=6):
    
    chars = string.ascii_letters + string.digits 
    
    short_code = ''.join(random.choice(chars) for _ in range(length))
    
    return short_code