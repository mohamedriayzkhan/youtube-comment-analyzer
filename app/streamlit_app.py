import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud
from collections import Counter

from transformers import (
    T5Tokenizer,
    T5ForConditionalGeneration
)
# ---------------------------------------------------
# PAGE CONFIG
# ---------------------------------------------------

st.set_page_config(
    page_title="YouTube Comment Analyzer",
    page_icon="📺",
    layout="wide"
)
@st.cache_resource
def load_t5():

    tokenizer = T5Tokenizer.from_pretrained(
        "t5-small"
    )

    model = T5ForConditionalGeneration.from_pretrained(
        "t5-small"
    )

    return tokenizer, model


tokenizer, model = load_t5()


def generate_summary(text):

    input_text = "summarize: " + text

    inputs = tokenizer.encode(
        input_text,
        return_tensors="pt",
        max_length=512,
        truncation=True
    )

    summary_ids = model.generate(
        inputs,
        max_length=80,
        min_length=20,
        num_beams=4,
        early_stopping=True
    )

    summary = tokenizer.decode(
        summary_ids[0],
        skip_special_tokens=True
    )

    return summary

# ---------------------------------------------------
# TITLE
# ---------------------------------------------------

st.title("📺 YouTube Comment Analyzer")
st.markdown(
    "Analyze YouTube comments using NLP, spaCy and Transformer Models"
)

# ---------------------------------------------------
# FILE UPLOAD
# ---------------------------------------------------

uploaded_file = st.file_uploader(
    "Upload Processed CSV File",
    type=["csv"]
)

# ---------------------------------------------------
# MAIN APP
# ---------------------------------------------------

if uploaded_file:

    df = pd.read_csv(uploaded_file)

    st.success("Dataset Loaded Successfully!")

    # ---------------------------------------------------
    # DATASET PREVIEW
    # ---------------------------------------------------

    st.subheader("Dataset Preview")

    st.dataframe(
        df.head(10),
        use_container_width=True
    )

    # ---------------------------------------------------
    # DATASET STATISTICS
    # ---------------------------------------------------

    st.subheader("Dataset Statistics")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Total Comments",
            len(df)
        )

    with col2:
        st.metric(
            "Columns",
            len(df.columns)
        )

    with col3:

        if "comment_length" in df.columns:

            st.metric(
                "Average Length",
                round(
                    df["comment_length"].mean(),
                    2
                )
            )

    # ---------------------------------------------------
    # SENTIMENT DISTRIBUTION
    # ---------------------------------------------------

    if "Sentiment" in df.columns:

        sentiment_counts = (
            df["Sentiment"]
            .value_counts()
        )

        st.subheader(
            "Sentiment Distribution"
        )

        fig, ax = plt.subplots(
            figsize=(8, 4)
        )

        sentiment_counts.plot(
            kind="bar",
            ax=ax
        )

        plt.xticks(rotation=0)

        st.pyplot(fig)

        # ---------------------------------------------------
        # PIE CHART
        # ---------------------------------------------------

        st.subheader(
            "Sentiment Pie Chart"
        )

        fig, ax = plt.subplots(
            figsize=(5, 5)
        )

        ax.pie(
            sentiment_counts,
            labels=sentiment_counts.index,
            autopct="%1.1f%%"
        )

        plt.tight_layout()
        st.pyplot(fig)

    # ---------------------------------------------------
    # WORD CLOUD
    # ---------------------------------------------------

    if "processed_text" in df.columns:

        st.subheader("Word Cloud")

        text = " ".join(
            str(x)
            for x in df["processed_text"]
            if pd.notnull(x)
        )

        wordcloud = WordCloud(
            width=1000,
            height=500,
            background_color="white"
        ).generate(text)

        fig, ax = plt.subplots(
            figsize=(12, 6)
        )

        ax.imshow(wordcloud)

        ax.axis("off")

        st.pyplot(fig)

    # ---------------------------------------------------
    # TOP 20 WORDS
    # ---------------------------------------------------

    if "processed_text" in df.columns:

        st.subheader(
            "Top 20 Most Frequent Words"
        )

        words = " ".join(
            str(x)
            for x in df["processed_text"]
            if pd.notnull(x)
        ).split()

        word_freq = Counter(words)

        top_words = word_freq.most_common(20)

        words = [w[0] for w in top_words]
        counts = [w[1] for w in top_words]

        fig, ax = plt.subplots(
            figsize=(12, 6)
        )

        ax.bar(words, counts)

        plt.xticks(rotation=45)

        ax.set_title(
            "Top 20 Most Frequent Words"
        )

        st.pyplot(fig)

    # ---------------------------------------------------
    # GENERATED SUMMARY
    # ---------------------------------------------------

    st.subheader(
        "Generated Summary"
    )

    try:

        comments_text = " ".join(
            df["Comment"]
            .dropna()
            .astype(str)
            .head(50)
        )
    

        summary = generate_summary(
            comments_text
        )

        st.success(summary)

    except Exception as e:

        st.error(
            f"Summary Generation Error: {e}"
        )

else:

    st.info(
        "Upload your processed dataset to begin analysis."
    )

