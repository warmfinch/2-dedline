lines = []
print("Введите текст (пустая строка для завершения):")

while True:
    line = input()
    if line == "":
        break
    lines.append(line)

text = " ".join(lines)

cleaned = ""
for char in text:
    if char.isalpha() or char.isdigit() or char == " ":
        cleaned += char

words = cleaned.lower().split()
word_stats = {}

for word in words:
    word_stats[word] = word_stats.get(word, 0) + 1

print(f"Статистика слов: {word_stats}")