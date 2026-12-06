
# ==========================================
# AI-POWERED PARAPHRASING TOOL
# Day 4 - Paragraph Paraphrasing
# ==========================================

# Import required libraries
import torch
import nltk

from transformers import AutoTokenizer
from transformers import AutoModelForSeq2SeqLM

from nltk.tokenize import sent_tokenize


# ==========================================
# STEP 1: SELECT AI MODEL
# ==========================================

MODEL_NAME = "Vamsi/T5_Paraphrase_Paws"


# ==========================================
# STEP 2: DOWNLOAD NLTK DATA
# ==========================================

print("Checking NLTK resources...")

nltk.download("punkt", quiet=True)
nltk.download("punkt_tab", quiet=True)


# ==========================================
# STEP 3: LOAD AI MODEL
# ==========================================

print("\nLoading AI model...")

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

model = AutoModelForSeq2SeqLM.from_pretrained(MODEL_NAME)

# Set model to evaluation mode
model.eval()

print("AI model loaded successfully!")


# ==========================================
# STEP 4: PARAPHRASE ONE SENTENCE
# ==========================================

def paraphrase_sentence(sentence):

    # Prepare input text
    input_text = "paraphrase: " + sentence + " </s>"

    # Convert sentence into tokens
    inputs = tokenizer(
        input_text,
        return_tensors="pt",
        max_length=256,
        truncation=True
    )

    # Generate paraphrased sentence
    with torch.no_grad():

        outputs = model.generate(
            **inputs,
            max_new_tokens=128,
            num_beams=4,
            do_sample=True,
            top_k=50,
            top_p=0.95,
            temperature=0.9,
            no_repeat_ngram_size=2,
            repetition_penalty=1.2
        )

    # Convert tokens into readable text
    result = tokenizer.decode(
        outputs[0],
        skip_special_tokens=True
    )

    return result


# ==========================================
# STEP 5: PARAPHRASE COMPLETE PARAGRAPH
# ==========================================

def paraphrase_text(paragraph):

    # Split paragraph into individual sentences
    sentences = sent_tokenize(paragraph)

    # Store paraphrased sentences
    paraphrased_sentences = []

    print("\nProcessing sentences...")

    # Paraphrase each sentence
    for index, sentence in enumerate(sentences, start=1):

        print(f"Processing sentence {index}...")

        result = paraphrase_sentence(sentence)

        paraphrased_sentences.append(result)

    # Combine all sentences into one paragraph
    final_text = " ".join(paraphrased_sentences)

    return final_text


# ==========================================
# STEP 6: RETURN MULTIPLE PARAPHRASES
# ==========================================

def paraphrase_multiple(sentence, number=3):

    input_text = "paraphrase: " + sentence + " </s>"

    inputs = tokenizer(
        input_text,
        return_tensors="pt",
        max_length=256,
        truncation=True
    )

    with torch.no_grad():

        outputs = model.generate(
            **inputs,
            max_new_tokens=128,
            num_return_sequences=number,
            do_sample=True,
            top_k=50,
            top_p=0.95,
            temperature=0.9,
            no_repeat_ngram_size=2,
            repetition_penalty=1.2
        )

    results = []

    for output in outputs:

        result = tokenizer.decode(
            output,
            skip_special_tokens=True
        )

        if result not in results:
            results.append(result)

    return results


# ==========================================
# END OF PARAPHRASER MODULE
# ==========================================
