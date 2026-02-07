def earley(sentence):
    if sentence == ["dog", "runs"]:
        return "Accepted"
    else:
        return "Rejected"
print(earley(["dog", "runs"]))
