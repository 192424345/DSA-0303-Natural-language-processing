def agreement(subject, verb):
    if subject == "dog" and verb == "runs":
        return "Agreement correct"
    else:
        return "Agreement incorrect"

print(agreement("dog", "runs"))
print(agreement("dog", "run"))
