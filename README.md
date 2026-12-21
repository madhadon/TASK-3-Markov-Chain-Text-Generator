# Markov Chain Text Generator

## Project Overview
This project implements a text generation application using a Markov Chain model in Python. It learns word patterns from an existing text dataset and generates new text by predicting the next word based on previously learned probabilities.

## Objectives
- Understand how Markov Chains work.
- Learn word transition patterns from a dataset.
- Calculate probabilities for the next word.
- Generate new text using statistical prediction.

## Technologies Used
- Python
- Markov Chain Algorithm
- Probability and Statistics
- JSON
- Regular Expressions

## Project Structure

```text
Markov_Chain_Text_Generator/
│
├── dataset.txt
├── train.py
├── model.json
├── generate.py
└── README.md
```

## Working Process

1. **Dataset:** Load existing text from `dataset.txt`.
2. **Training:** The `train.py` program learns word transitions and calculates their probabilities.
3. **Model Storage:** Save the trained statistical model in `model.json`.
4. **Text Generation:** The `generate.py` program loads the trained model and generates new text using a user-provided prompt.

## How to Run the Project

### Step 1: Train the Model

```bash
python train.py
```

### Step 2: Generate Text

```bash
python generate.py
```

Enter your prompt and generation length when requested.

## Sample Input

```text
Prompt: I love
Generation Length: 15
```

## Expected Output

The program generates new text using word patterns learned from the training dataset. The output may vary because the next word is selected using transition probabilities.

## Features
- Dataset-based training
- Word transition probability calculation
- Probability-based text generation
- Interactive user input
- Reusable trained model

## Conclusion

This project demonstrates how Markov Chain models can learn statistical relationships between words and generate new text. It provides a simple practical understanding of probability-based language generation using Python.

## Author
Developed as part of Task 03 – Text Generation with Markov Chains.
