
import csv

from paraphraser import paraphrase_text
from evaluation import evaluate_paraphrase

from test_data import test_sentences


# Store test results
results = []

print("\n================================")
print("      MODEL PERFORMANCE TEST")
print("================================")


# Test every sentence
for index, sentence in enumerate(test_sentences, start=1):

    print(f"\nTesting sentence {index}")

    print("Original:", sentence)

    # Generate paraphrase
    generated = paraphrase_text(sentence)

    print("Generated:", generated)

    # Evaluate generated text
    scores = evaluate_paraphrase(
        sentence,
        generated
    )

    # Store results
    results.append({

        "Test Number": index,
        "Original Text": sentence,
        "Generated Text": generated,
        "BLEU": scores["bleu"],
        "ROUGE-1": scores["rouge1"],
        "ROUGE-2": scores["rouge2"],
        "ROUGE-L": scores["rougeL"],
        "Semantic Similarity": scores["similarity"]

    })


# Save results to CSV
with open("test_results.csv", "w", newline="", encoding="utf-8") as file:

    writer = csv.DictWriter(
        file,
        fieldnames=results[0].keys()
    )

    writer.writeheader()

    writer.writerows(results)


print("\n================================")
print("       TESTING COMPLETED")
print("================================")

print("\nResults saved in test_results.csv")
