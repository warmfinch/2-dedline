text = input("Введите текст: ")

cleaned = ""
for char in text:
    if char.isalpha() or char == " ":
        cleaned += char

words = cleaned.lower().split()

longest = max(words, key=len)
shortest = min(words, key=len)
avg_len = sum(len(w) for w in words) / len(words)

freq = {}
for w in words:
    freq[w] = freq.get(w, 0) + 1

top5 = sorted(freq.items(), key=lambda x: x[1], reverse=True)[:5]

print(f"Самое длинное слово: {longest}")
print(f"Самое короткое слово: {shortest}")
print(f"Средняя длина: {avg_len:.1f}")
print(f"Топ-5 слов: {top5}")