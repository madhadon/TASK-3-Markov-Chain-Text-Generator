
import re
import json
from collections import defaultdict, Counter

# Read existing dataset
with open("dataset.txt", "r", encoding="utf-8") as file:
    text = file.read().lower()

words = re.findall(r"\b[\w']+\b", text)

# Build Markov Chain
transitions = defaultdict(Counter)

for i in range(len(words) - 1):
    current_word = words[i]
    next_word = words[i + 1]
    transitions[current_word][next_word] += 1

# Calculate probabilities
model = {}

for current_word, next_words in transitions.items():
    total = sum(next_words.values())

    model[current_word] = {
        word: count / total
        for word, count in next_words.items()
    }

# Save model
with open("model.json", "w", encoding="utf-8") as file:
    json.dump(model, file, indent=4)

print("Dataset loaded successfully!")
print("Word patterns learned successfully!")
print("Transition probabilities calculated!")
print("Model saved as model.json")
