
# Sample texts for token counting

sentence = "Large language models can understand and generate human language."

paragraph = """
Artificial Intelligence is changing the way businesses work.
Large Language Models help companies automate customer support,
summarize documents, answer questions and extract useful information.
However, their performance depends on the quality of data and prompts.
"""

page = """
Large Language Models are a type of artificial intelligence model
trained on large amounts of text data. They can understand questions,
generate responses, summarize information and perform different
language-related tasks.

These models use tokens instead of directly processing complete words.
A token can represent a complete word, part of a word or even a
punctuation mark. The number of tokens depends on the tokenizer used
by the model.

Context window refers to the maximum number of tokens a model can
process in a single interaction. A larger context window allows the
model to handle longer documents and conversations.

Businesses use LLMs for customer support, document processing,
content generation and data extraction. However, LLMs can sometimes
generate incorrect information, so their outputs should be verified.
"""

json_text = """
{
    "ticket_id": 1045,
    "customer": "Arun",
    "issue": "Payment failed",
    "priority": "High",
    "status": "Open",
    "message": "I completed the payment but the order is not confirmed."
}
"""

tamil_sentence = "செயற்கை நுண்ணறிவு தொழில்நுட்பம் வணிகங்களின் வளர்ச்சிக்கு உதவுகிறது."

# Store all texts in one dictionary
sample_texts = {
    "Sentence": sentence,
    "Paragraph": paragraph,
    "Page": page,
    "JSON": json_text,
    "Tamil Sentence": tamil_sentence
}
