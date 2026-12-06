
from paraphraser import paraphrase_text

from text_checker import (
    check_spelling,
    check_readability,
    find_repeated_words,
    check_sentence_length
)

from evaluation import evaluate_paraphrase


def get_paragraph():
    print("\nEnter your paragraph.")
    print("Press Enter on an empty line when finished.\n")

    lines = []

    while True:
        line = input()

        if line == "":
            break

        lines.append(line)

    return " ".join(lines)


def main():

    print("=" * 50)
    print("       AI-POWERED PARAPHRASING TOOL")
    print("=" * 50)

    original_text = get_paragraph()

    if not original_text.strip():
        print("\nPlease enter some text.")
        return

    try:
        print("\nGenerating paraphrase...")
        generated_text = paraphrase_text(original_text)

        print("\n--- ORIGINAL TEXT ---")
        print(original_text)

        print("\n--- PARAPHRASED TEXT ---")
        print(generated_text)

        print("\n--- SPELLING CHECK ---")
        corrected_text = check_spelling(generated_text)
        print("Suggested correction:")
        print(corrected_text)

        print("\n--- READABILITY ANALYSIS ---")
        readability = check_readability(generated_text)
        print(readability)

        print("\n--- REPEATED WORDS ---")
        repeated = find_repeated_words(generated_text)
        print(repeated)

        print("\n--- SENTENCE LENGTH ---")
        sentence_length = check_sentence_length(generated_text)
        print(sentence_length)

        print("\n--- PARAPHRASE EVALUATION ---")

        reference = input(
            "\nEnter a reference paraphrase for evaluation "
            "(or press Enter to skip): "
        )

        if reference.strip():
            results = evaluate_paraphrase(
                reference,
                generated_text
            )
            print(results)
        else:
            print("Evaluation skipped.")

    except Exception as error:
        print("\nSomething went wrong.")
        print("Error:", error)

    print("\n" + "=" * 50)
    print("              PROCESS COMPLETED")
    print("=" * 50)


if __name__ == "__main__":
    main()
