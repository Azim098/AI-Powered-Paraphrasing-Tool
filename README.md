# AI-Powered Paraphrasing Tool

## Project Overview

The AI-Powered Paraphrasing Tool is a Python-based application that uses Natural Language Processing (NLP) and a Transformer-based language model to rewrite sentences and paragraphs while attempting to preserve their original meaning.

The application also provides spelling suggestions, readability analysis, repeated-word detection, sentence-length analysis, and paraphrasing evaluation.

## Features

- **AI Paraphrasing:** Uses a pretrained T5 model to generate alternative sentences.
- **Paragraph Processing:** Processes paragraphs sentence by sentence.
- **Spelling Suggestions:** Uses TextBlob to identify and suggest spelling corrections.
- **Readability Analysis:** Uses Textstat to calculate readability scores.
- **Repeated Word Detection:** Identifies repeated words in generated text.
- **Sentence Analysis:** Checks sentence length.
- **Evaluation:** Uses BLEU, ROUGE, and semantic similarity metrics.
- **Performance Analysis:** Saves test results in CSV format and visualizes semantic similarity.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Hugging Face Transformers | Loads the T5 paraphrasing model |
| PyTorch | Deep learning framework |
| NLTK | Sentence tokenization |
| TextBlob | Spelling suggestions |
| Textstat | Readability analysis |
| Evaluate | BLEU evaluation |
| ROUGE Score | Text-overlap evaluation |
| Sentence Transformers | Semantic similarity |
| Pandas | Data analysis |
| Matplotlib | Visualization |

## Project Structure

```text
AI-Paraphrasing-Tool/
│
├── main.py
├── paraphraser.py
├── text_checker.py
├── evaluation.py
├── test_data.py
├── testing.py
├── performance.py
├── requirements.txt
├── test_results.csv
└── README.md
```

## How It Works

1. The user enters a sentence or paragraph.
2. NLTK separates the paragraph into individual sentences.
3. The T5 model generates paraphrased sentences.
4. The application performs spelling and readability checks.
5. Repeated words and sentence lengths are analysed.
6. Evaluation metrics can compare the generated text with a reference paraphrase.
7. Test results can be saved and visualized.

## Installation

Clone the repository:

```bash
git clone https://github.com/Azim098/AI-Powered-Paraphrasing-Tool.git
```

Move into the project directory:

```bash
cd AI-Paraphrasing-Tool
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python main.py
```

The pretrained model may need to download the first time it runs.

## Evaluation Metrics

The project uses:

- **BLEU:** Measures word overlap with a reference paraphrase.
- **ROUGE:** Measures overlapping words and sequences.
- **Semantic Similarity:** Estimates how closely the original meaning and generated text are related.

These metrics provide useful signals, but none alone proves that a paraphrase is accurate or grammatically correct. Human review is important.

## Limitations

- The generated paraphrase may occasionally change the original meaning.
- The pretrained model may produce repetitive or awkward sentences.
- TextBlob provides basic spelling suggestions, not comprehensive grammar correction.
- BLEU and ROUGE depend on the quality of the reference text.
- Large models require additional memory and processing time.
- The current prototype does not provide a graphical user interface.

## Future Improvements

- Build a web interface using Streamlit or Flask.
- Add multiple paraphrasing styles, such as formal, simple, and academic.
- Improve grammar checking.
- Add more robust evaluation using human-reviewed reference paraphrases.
- Support exporting results to PDF and Word.
- Improve paragraph-level context preservation.

## Project Status

Completed as a Python and NLP learning project. Model quality and evaluation results should be validated using a suitable test dataset before making performance claims.