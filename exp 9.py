import re
def pos_tag(sentence):
    words = sentence.split()
    tags = []
    for word in words:
        if re.fullmatch(r'\d+', word):
            tags.append((word, 'NUM'))
        elif word.endswith("ing"):
            tags.append((word, 'VBG'))
        elif word.lower() in ['a', 'an', 'the']:
            tags.append((word, 'DET'))
        else:
            tags.append((word, 'NN'))
    return tags
sentence = "the boy is running 5"
print(pos_tag(sentence))
