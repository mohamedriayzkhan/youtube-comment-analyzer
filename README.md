# 📺 YouTube Comment Analyzer

A Transformer-based NLP application that analyzes YouTube comments and reviews using Sentiment Analysis, Text Preprocessing, Data Visualization, and Text Summarization.

---

## 🚀 Project Overview

The YouTube Comment Analyzer is an NLP-powered web application that helps users analyze audience feedback from YouTube comments or review datasets.

The project performs:

- Text Preprocessing using spaCy
- Sentiment Analysis using Transformer Models
- Data Visualization
- Word Frequency Analysis
- Text Summarization using T5 Transformer (Encoder-Decoder)
- Interactive Dashboard using Streamlit

---

## 🎯 Problem Statement

Analyzing thousands of YouTube comments manually is time-consuming and inefficient.

This project automates the process by:

- Identifying audience sentiment
- Visualizing sentiment distribution
- Extracting important words
- Generating concise summaries of large comment datasets

---

## 🛠 Technologies Used

| Technology | Purpose |
|------------|----------|
| Python | Core Programming |
| Pandas | Data Manipulation |
| NumPy | Numerical Computation |
| spaCy | NLP Preprocessing |
| Hugging Face Transformers | Sentiment Analysis & Summarization |
| TensorFlow | Deep Learning Framework |
| Matplotlib | Data Visualization |
| WordCloud | Word Cloud Generation |
| Streamlit | Web Application |
| Git & GitHub | Version Control |

---

## 🧠 NLP Techniques Used

### 1. Text Preprocessing

- Lowercasing
- Removing Special Characters
- Removing Punctuation
- Tokenization
- Stop Word Removal
- Lemmatization

### 2. Sentiment Analysis

Transformer-based sentiment classification:

- Positive
- Neutral
- Negative

### 3. Text Summarization

T5 Transformer Model:

- Encoder reads and understands comments.
- Attention mechanism identifies important information.
- Decoder generates concise summaries.

---

## 🔄 Project Workflow

```text
Dataset
   ↓
Data Cleaning
   ↓
spaCy Preprocessing
   ↓
Transformer Sentiment Analysis
   ↓
Visualization
   ↓
Word Cloud Generation
   ↓
T5 Summarization
   ↓
Streamlit Dashboard
```

---

## 📂 Project Structure

```text
youtube_comment_analyzer/
│
├── app/
│   └── streamlit_app.py
│
├── data/
│   ├── raw/
│   └── processed/
│
├── models/
│
├── notebooks/
│   ├── 01_data_understanding.ipynb
│   ├── 02_preprocessing.ipynb
│   ├── 03_spacy_processing.ipynb
│   ├── 04_transformer_sentiment.ipynb
│   ├── 05_visualization.ipynb
│   └── 06_comment_summarization.ipynb
│
├── src/
│   ├── data_loader.py
│   ├── preprocessing.py
│   ├── sentiment_model.py
│   └── visualization.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 📊 Features

### ✅ Dataset Upload

Upload a CSV file containing comments and sentiment labels.

### ✅ Sentiment Analysis

Classifies comments into:

- Positive
- Neutral
- Negative

### ✅ Data Visualization

- Sentiment Distribution Bar Chart
- Sentiment Pie Chart

### ✅ Word Analysis

- Word Cloud
- Most Frequent Words

### ✅ Comment Summarization

Generates concise summaries using the T5 Transformer model.

---

## 📈 Sample Output

### Sentiment Distribution

- Positive Comments
- Neutral Comments
- Negative Comments

### Summary Example

> Most users appreciated the content and found it informative. Some users expressed concerns regarding presentation quality and clarity.

---

## ▶️ Installation

Clone the repository:

```bash
git clone https://github.com/mohamedriayzkhan/youtube-comment-analyzer.git
```

Move into the project folder:

```bash
cd youtube-comment-analyzer
```

Create virtual environment:

```bash
python -m venv tfenv
```

Activate environment:

Linux/macOS

```bash
source tfenv/bin/activate
```

Windows

```bash
tfenv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## ▶️ Run Streamlit App

```bash
streamlit run app/streamlit_app.py
```

Application will open at:

```text
http://localhost:8501
```

---

## 📚 Dataset

Dataset Source:

- Kaggle YouTube Comments Dataset

The dataset contains YouTube comments and sentiment labels used for analysis and summarization.

---

## 👨‍💻 Author

**Mohamed Riayz Khan**

B.Sc. Information Technology

Passionate about:

- Natural Language Processing (NLP)
- Machine Learning
- Deep Learning
- Data Science
- Web Development

GitHub:
https://github.com/mohamedriayzkhan

---

## ⭐ Future Enhancements

- Real-time YouTube API Integration
- Advanced Transformer Models
- Topic Modeling
- Multi-language Comment Analysis
- Live Dashboard Analytics

---

## 📜 License

This project is developed for educational and learning purposes.
