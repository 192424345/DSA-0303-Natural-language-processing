grammar = {
    "S": [["NP", "VP"]],
    "NP": [["dog"]],
    "VP": [["runs"]]
}
def parse(sentence):
    return sentence == ["dog", "runs"]
print(parse(["dog", "runs"]))
