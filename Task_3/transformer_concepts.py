
import numpy as np
import matplotlib.pyplot as plt
from transformers import pipeline
import os

# Create output folder automatically
output_folder = os.path.join(os.path.dirname(__file__), "output")
os.makedirs(output_folder, exist_ok=True)


# ----------------------------------
# 1. Single-Head Self Attention
# ----------------------------------

print("\n----- Single-Head Self Attention -----")

X = np.array([
    [1, 0, 1, 0],
    [0, 2, 0, 2],
    [1, 1, 1, 1],
    [2, 0, 2, 0]
], dtype=float)

Wq = np.eye(4)
Wk = np.eye(4)
Wv = np.eye(4)

Q = X @ Wq
K = X @ Wk
V = X @ Wv

scores = Q @ K.T / np.sqrt(4)


# Row-wise softmax
def softmax(values):
    exp_values = np.exp(values - np.max(values, axis=1, keepdims=True))
    return exp_values / np.sum(exp_values, axis=1, keepdims=True)


attention_weights = softmax(scores)
attention_output = attention_weights @ V

row_sums = np.sum(attention_weights, axis=1)

print("Attention Weights (4x4):")
print(np.round(attention_weights, 3))

print("\nRow sums:")
print(np.round(row_sums, 3))

print("\nSingle-head Attention Output:")
print(np.round(attention_output, 3))


# ----------------------------------
# 2. Multi-Head Self Attention
# ----------------------------------

print("\n----- Multi-Head Self Attention -----")

head1_Wq = np.array([
    [1, 0],
    [0, 1],
    [1, 0],
    [0, 1]
], dtype=float)

head1_Wk = head1_Wq.copy()
head1_Wv = head1_Wq.copy()

head2_Wq = np.array([
    [0, 1],
    [1, 0],
    [0, 1],
    [1, 0]
], dtype=float)

head2_Wk = head2_Wq.copy()
head2_Wv = head2_Wq.copy()

# First attention head
Q1 = X @ head1_Wq
K1 = X @ head1_Wk
V1 = X @ head1_Wv

scores1 = Q1 @ K1.T / np.sqrt(2)
weights1 = softmax(scores1)
output1 = weights1 @ V1

# Second attention head
Q2 = X @ head2_Wq
K2 = X @ head2_Wk
V2 = X @ head2_Wv

scores2 = Q2 @ K2.T / np.sqrt(2)
weights2 = softmax(scores2)
output2 = weights2 @ V2

# Concatenate both heads
combined_heads = np.concatenate((output1, output2), axis=1)

print("\nConcatenated Head Output:")
print(np.round(combined_heads, 3))

# Output projection
Wo = np.array([
    [1, 0, 0.5, 0],
    [0, 1, 0, 0.5],
    [0.5, 0, 1, 0],
    [0, 0.5, 0, 1]
])

final_output = combined_heads @ Wo

print("\nOutput Projection:")
print(np.round(final_output, 3))


# ----------------------------------
# 3. Sinusoidal Positional Encoding
# ----------------------------------

print("\n----- Positional Encoding -----")

positions = 10
dimensions = 8

positional_encoding = np.zeros((positions, dimensions))

for pos in range(positions):
    for i in range(dimensions):
        if i % 2 == 0:
            positional_encoding[pos, i] = np.sin(
                pos / (10000 ** (i / dimensions))
            )
        else:
            positional_encoding[pos, i] = np.cos(
                pos / (10000 ** ((i - 1) / dimensions))
            )

print("\nPositional Encoding (10 x 8):")
print(np.round(positional_encoding, 3))

# Plot the positional encoding
plt.figure(figsize=(10, 5))

plt.imshow(positional_encoding, cmap="viridis", aspect="auto")

plt.colorbar(label="Encoding Value")
plt.xlabel("Dimensions")
plt.ylabel("Positions")
plt.title("Sinusoidal Positional Encoding")

plt.xticks(range(dimensions))
plt.yticks(range(positions))

plt.tight_layout()

# Save graph inside output folder
plot_path = os.path.join(output_folder, "positional_encoding.png")
plt.savefig(plot_path)

plt.show()


# ----------------------------------
# 4. BERT Fill-Mask Example
# ----------------------------------

print("\n----- BERT Fill-Mask Example -----")

fill_mask = pipeline(
    "fill-mask",
    model="bert-base-uncased"
)

sentence = "The movie was very [MASK]"

bert_result = fill_mask(sentence)

print("Input Sentence:", sentence)
print("\nBERT Predictions:")

bert_output = "BERT Fill-Mask Results\n"
bert_output += "Input Sentence: " + sentence + "\n\n"

for result in bert_result[:3]:
    prediction = result["token_str"]
    score = result["score"]

    print(prediction, ":", round(score, 4))

    bert_output += prediction + " : " + str(round(score, 4)) + "\n"


# ----------------------------------
# 5. GPT-2 Text Generation
# ----------------------------------

print("\n----- GPT-2 Text Generation -----")

text_generator = pipeline(
    "text-generation",
    model="gpt2"
)

prompt = "Transformers are useful in natural language processing because"

generated_text = text_generator(
    prompt,
    max_new_tokens=40,
    num_return_sequences=1,
    do_sample=True,
    temperature=0.7,
    pad_token_id=50256
)

gpt_output = generated_text[0]["generated_text"]

print("Input Prompt:", prompt)
print("\nGenerated Text:")
print(gpt_output)


# ----------------------------------
# 6. Save Results to Output Folder
# ----------------------------------

# Save attention and positional encoding results
attention_file = os.path.join(
    output_folder, "attention_results.txt"
)

with open(attention_file, "w", encoding="utf-8") as file:

    file.write("SINGLE-HEAD SELF ATTENTION\n\n")
    file.write("Attention Weights (4x4):\n")
    file.write(np.array2string(np.round(attention_weights, 3)))
    file.write("\n\nRow Sums:\n")
    file.write(np.array2string(np.round(row_sums, 3)))
    file.write("\n\nSingle-head Attention Output:\n")
    file.write(np.array2string(np.round(attention_output, 3)))

    file.write("\n\nMULTI-HEAD SELF ATTENTION\n\n")
    file.write("Concatenated Heads:\n")
    file.write(np.array2string(np.round(combined_heads, 3)))
    file.write("\n\nOutput Projection:\n")
    file.write(np.array2string(np.round(final_output, 3)))

    file.write("\n\nPOSITIONAL ENCODING (10x8)\n\n")
    file.write(np.array2string(np.round(positional_encoding, 3)))


# Save BERT and GPT-2 results
huggingface_file = os.path.join(
    output_folder, "huggingface_results.txt"
)

with open(huggingface_file, "w", encoding="utf-8") as file:
    file.write(bert_output)
    file.write("\n\nGPT-2 Text Generation\n\n")
    file.write("Input Prompt: " + prompt + "\n\n")
    file.write("Generated Text:\n" + gpt_output)


print("\n----- Results Saved Successfully -----")
print("Attention results:", attention_file)
print("Positional encoding graph:", plot_path)
print("Hugging Face results:", huggingface_file)

print("\nTask 3 Completed Successfully!")
