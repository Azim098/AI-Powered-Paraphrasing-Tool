
import pandas as pd
import matplotlib.pyplot as plt

# Read testing results
data = pd.read_csv("test_results.csv")

# Display results
print(data[[
    "Test Number",
    "BLEU",
    "ROUGE-1",
    "Semantic Similarity"
]])

# Create semantic similarity chart
plt.figure(figsize=(10, 5))

plt.bar(
    data["Test Number"],
    data["Semantic Similarity"]
)

plt.xlabel("Test Number")

plt.ylabel("Semantic Similarity")

plt.title("AI Paraphrasing Performance")

plt.ylim(0, 1)

plt.show()
