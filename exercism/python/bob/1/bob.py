def response(hey_bob):
    hey_bob = hey_bob.strip()
    
    is_question = hey_bob.endswith("?")
    is_yelling = hey_bob.isupper() and any(c.isalpha() for c in hey_bob)
    if is_yelling:
        if is_question:
            return "Calm down, I know what I'm doing!"
        return "Whoa, chill out!"
    if is_question:
        return "Sure."
    if not hey_bob:
        return "Fine. Be that way!"
    
    return "Whatever."
        