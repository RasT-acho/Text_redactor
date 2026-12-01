text = "Очень длинный текст, который нужно разбить на строки по 100 символов, и если это не сделать, то ничего не произойдёт и все останутся живы. В прочем говоря, как и при разделении."

def analyze_text(s: str):
    length = len(s)
    words = len(s.split())
    lines = (length - 1) // 100 + 1 if length > 0 else 0
    print(f"Символов: {length}, Слов: {words}, Строк: {lines}")

def print_formatted(s: str, width: int = 100):
    for i in range(0, len(s), width):
        line_num = i // width + 1
        print(f"{line_num}. {s[i : i + width]}")

# Теперь РЕАЛЬНО вызываем функции, а не печатаем их названия:
analyze_text(text)
print_formatted(text, width=40) # для наглядности по 40 символов
print("Букв 'о' в тексте:", text.count('о'))
