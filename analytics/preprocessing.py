
import re
import nltk

from nltk.corpus import stopwords
from nltk.stem import PorterStemmer, WordNetLemmatizer
from nltk.tokenize import TreebankWordTokenizer


# Initialize NLP tools
tokenizer = TreebankWordTokenizer()
stemmer = PorterStemmer()
lemmatizer = WordNetLemmatizer()

# Load English stopwords
# Keep negative words because they are important for sentiment.
stop_words = set(stopwords.words('english'))
stop_words -= {'not', 'no', 'nor'}


def clean_text(text):
    """
    Clean customer review text.
    """

    if not isinstance(text, str):
        return ""

    # Convert to lowercase
    text = text.lower()

    # Remove URLs
    text = re.sub(r'https?://\S+|www\.\S+', '', text)

    # Remove HTML tags
    text = re.sub(r'<.*?>', '', text)

    # Keep only letters and spaces
    text = re.sub(r'[^a-z\s]', ' ', text)

    # Remove extra spaces
    text = re.sub(r'\s+', ' ', text).strip()

    return text


def tokenize_text(text):
    """
    Split cleaned text into individual words.
    """

    cleaned = clean_text(text)

    return tokenizer.tokenize(cleaned)


def remove_stopwords(tokens):
    """
    Remove common English words while preserving negation.
    """

    return [
        word for word in tokens
        if word not in stop_words
    ]


def apply_stemming(tokens):
    """
    Apply Porter stemming.
    """

    return [
        stemmer.stem(word)
        for word in tokens
    ]


def apply_lemmatization(tokens):
    """
    Convert words into their base forms.
    """

    return [
        lemmatizer.lemmatize(word)
        for word in tokens
    ]


def preprocess_review(text):
    """
    Complete NLP preprocessing pipeline.
    """

    cleaned_text = clean_text(text)

    tokens = tokenize_text(cleaned_text)

    filtered_tokens = remove_stopwords(tokens)

    stemmed_words = apply_stemming(filtered_tokens)

    lemmatized_words = apply_lemmatization(filtered_tokens)

    return {
        'original_text': text,
        'cleaned_text': cleaned_text,
        'tokens': tokens,
        'filtered_tokens': filtered_tokens,
        'stemmed_words': stemmed_words,
        'lemmatized_words': lemmatized_words,
        'processed_text': ' '.join(lemmatized_words)
    }
