#Task 1   
    # upper()
    # 	.lower()
    # 	.capitalize()
    # 	.title()
    # 	.swapcase()
    # 	Reverse using slicing [::-1]
    # 	Use len() to count characters
    # 	Use 'a' in word to check membership

word = "piotr"
print(word.upper())
print(word.lower())
print(word.capitalize())
print(word.title())
print(word.swapcase())
print(word[::-1])
print('a' in word)

# Task 2

# 	.strip(), .lstrip(), .rstrip()
# 	.replace() to change characters
# 	.count() to count letters
# 	.startswith() and .endswith() to check word patterns

word = " Hummmingbird "
print(word.strip())
print(word.lstrip())
print(word.rstrip())
print(word.replace("H", "J"))
print(word.count("m"))
print(word.startswith(" "))
print(word.endswith(" "))


# Task 3
# 	.split() and .splitlines() to break text up
# 	'separator'.join() to rejoin text
# 	.zfill() to pad numbers
# 	Write a clean() function that lowercases and trims text

sentence = " Hummmingbird starts singing at 9 am sharp"

print(sentence.split())
print(sentence.splitlines())
print("-".join(sentence.split()))
print(sentence.zfill(50))

def clean(text):
    return text.lower().strip()

print(clean(sentence))
