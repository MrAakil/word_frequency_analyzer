text = input("Enter a paragraph: ").lower()

words = text.split()
freq = {}

for w in words:
    w = w.strip(".,!?;:'\"()[]{}")
    if w:
        freq[w] = freq.get(w, 0) + 1

print("\n Word Frequency:")
for word, count in freq.items():
    print(word, "->", count)

top = sorted(freq.items(), key=lambda x: x[1], reverse=True)[:3]

print("\n Top 3 words:")
for word, count in top:
    print(word, "-", count)
