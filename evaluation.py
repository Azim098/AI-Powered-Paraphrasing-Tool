
# Import required libraries

import evaluate
from sentence_transformers import SentenceTransformer
from sentence_transformers import util


# Load BLEU metric
bleu_metric = evaluate.load("bleu")

# Load semantic similarity model
similarity_model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)


# Main evaluation function
def evaluate_paraphrase(original, generated):

    # BLEU Score
    bleu_result = bleu_metric.compute(
        predictions=[generated],
        references=[[original]]
    )

    bleu_score = bleu_result["bleu"]

    # ROUGE Score
    from rouge_score import rouge_scorer

    scorer = rouge_scorer.RougeScorer(
        ["rouge1", "rouge2", "rougeL"],
        use_stemmer=True
    )

    rouge_result = scorer.score(
        original,
        generated
    )

    # Semantic Similarity
    embeddings = similarity_model.encode(
        [original, generated],
        convert_to_tensor=True
    )

    similarity_score = util.cos_sim(
        embeddings[0],
        embeddings[1]
    ).item()

    # Display results
    print("\n========== EVALUATION REPORT ==========")

    print("\nBLEU Score:")
    print(round(bleu_score, 4))

    print("\nROUGE-1:")
    print(round(rouge_result["rouge1"].fmeasure, 4))

    print("\nROUGE-2:")
    print(round(rouge_result["rouge2"].fmeasure, 4))

    print("\nROUGE-L:")
    print(round(rouge_result["rougeL"].fmeasure, 4))

    print("\nSemantic Similarity:")
    print(round(similarity_score, 4))

    print("\n=======================================")

    return {
        "bleu": bleu_score,
        "rouge1": rouge_result["rouge1"].fmeasure,
        "rouge2": rouge_result["rouge2"].fmeasure,
        "rougeL": rouge_result["rougeL"].fmeasure,
        "similarity": similarity_score
    }
