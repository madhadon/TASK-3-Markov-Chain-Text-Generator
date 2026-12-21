
import json
import random
import re

# Load trained model
with open("model.json", "r", encoding="utf-8") as file:
    model = json.load(file)

print("=" * 45)
print("       MARKOV CHAIN TEXT GENERATOR")
print("=" * 45)

prompt = input("\nEnter your prompt: ").lower()
length = int(input("Enter generation length: "))

words = re.findall(r"\b[\w']+\b", prompt)

if not words:
    print("Please enter a valid prompt.")
else:
    generated = words[:]
    current = words[-1]

    for _ in range(length):
        choices = model.get(current)

        if not choices:
            print("No learned continuation for:", current)
            break

        next_words = list(choices.keys())
        probabilities = list(choices.values())

        next_word = random.choices(
            next_words,
            weights=probabilities,
            k=1
        )[0]

        generated.append(next_word)
        current = next_word

    print("\nGenerated Text:")
    print(" ".join(generated))

print("\nPROCESS COMPLETED!")
