
# Import TextBlob
from textblob import TextBlob


# Function to check spelling
def check_spelling(text):

    # Convert text into TextBlob object
    blob = TextBlob(text)

    # Correct spelling
    corrected_text = str(blob.correct())

    return corrected_text


# Function to compare original and corrected text
def check_text_quality(text):

    corrected_text = check_spelling(text)

    print("\nText Quality Report")

    print("\nOriginal Text:")
    print(text)

    print("\nCorrected Text:")
    print(corrected_text)

    if text == corrected_text:

        print("\nNo spelling changes suggested.")

    else:

        print("\nSome spelling corrections were suggested.")

    return corrected_text


# Import readability library
import textstat


# Function to calculate readability
def check_readability(text):

    # Calculate Flesch Reading Ease score
    score = textstat.flesch_reading_ease(text)

    print("\nREADABILITY REPORT")

    print("Readability Score:", round(score, 2))

    if score >= 70:
        print("Reading Level: Easy")

    elif score >= 50:
        print("Reading Level: Moderate")

    else:
        print("Reading Level: Difficult")

    return score


# Function to find repeated words
def find_repeated_words(text):

    words = text.lower().split()

    repeated = []

    for word in words:

        clean_word = word.strip(".,!?;:")

        if words.count(word) > 1 and clean_word not in repeated:

            repeated.append(clean_word)

    print("\nREPEATED WORD REPORT")

    if repeated:

        print("Repeated words:", repeated)

    else:

        print("No repeated words found.")

    return repeated


# Function to check sentence length
def check_sentence_length(text):

    sentences = textstat.sentence_count(text)

    words = textstat.lexicon_count(text, removepunct=True)

    if sentences > 0:
        average = words / sentences
    else:
        average = 0

    print("\nSENTENCE LENGTH REPORT")

    print("Total sentences:", sentences)

    print("Average words per sentence:", round(average, 2))

    return average
