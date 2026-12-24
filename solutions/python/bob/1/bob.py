"""Determine what Bob will reply to someone when they say something to him or ask him a question"""

def response(hey_bob):
    """function to identify bob's response"""
    #pass
    if hey_bob == "" or hey_bob.isspace():
        return "Fine. Be that way!"

    if hey_bob.isupper() and hey_bob.strip().endswith("?"):
        return "Calm down, I know what I'm doing!"

    if hey_bob.isupper():
        return "Whoa, chill out!"
    
    if hey_bob.strip().endswith("?"):
        return "Sure."

    return "Whatever."
