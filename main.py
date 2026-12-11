text = input("Paste some text: ")
chars = len(text)
words = len(text.split())
tokens = round(chars / 4)

print(f"Characters: {chars}")
print(f"Words: {words}")
print(f"Estimated tokens: {tokens}") 

cost = tokens * 3.00 / 1_000_000
print(f"Estimated cost: ${cost:.6f}")