# Word Frequency Analyzer 
txt = input("Enter a text or a pragraph: ")
c = txt.lower()
words = c.split()

punctuations = ":;().,?!-+"

for p in punctuations:
    c = c.replace(p, " ")


dictionary = {}

for word in words:
    if word in dictionary:
        dictionary[word] += 1
    else:
        dictionary[word] = 1

print(dictionary)     
