"""
utils.py
Helper functions for URL Shortener
"""

import string
import random

def generate_short(length=6):
    chars = string.ascii_letters + string.digits
    return ''.join(random.choice(chars) for _ in range(length))
