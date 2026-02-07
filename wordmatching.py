def matchwords(words):
    ctr = 0
    lst = []
    for word in words:
        if len(word) > 1 and word[0] == word[-1]:
            ctr += 1
            lst.append(word)

    print("list of word with same first and last letter:\n", lst)
    return ctr

count = matchwords(['abc', 'xyz', 'aba', '1221'])
print("Number of words with same first and last letter:", count)