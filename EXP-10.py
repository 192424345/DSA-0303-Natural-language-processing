def transform(words):
    tags = [(word, 'NN') for word in words]
    for i, (word, tag) in enumerate(tags):
        if word.endswith("ing"):
            tags[i] = (word, 'VBG')
    return tags
sentence = "birds are flying".split()
print(transform(sentence))
