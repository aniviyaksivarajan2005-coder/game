# magic_ball.py

import random

responses = [
    "Yes, definitely.",
    "It is certain.",
    "Reply hazy, try again.",
    "Cannot predict now.",
    "Don't count on it.",
    "My reply is no.",
    "Outlook good.",
    "Signs point to yes.",
    "Very doubtful.",
    "Ask again later."
]

def get_response():
    return random.choice(responses)
