import nltk
from nltk.sentiment.vader import SentimentIntensityAnalyzer
from textblob import TextBlob
from deep_translator import GoogleTranslator

nltk.download('vader_lexicon', quiet=True)
nltk.download('punkt', quiet=True)
nltk.download('averaged_perceptron_tagger', quiet=True)


def analyze_sentiment(text):

    # Clean the text
    text = text.strip()

    # Check if input is empty
    if not text:
        return None, None, None

    # Translate to English automatically
    try:
        translated_text = GoogleTranslator(
            source='auto',
            target='english'
        ).translate(text)

        if translated_text:
            text = translated_text

    except Exception as e:
        pass

    # VADER analysis
    sia = SentimentIntensityAnalyzer()
    vader_scores = sia.polarity_scores(text)
    vader_compound = vader_scores['compound']

    # TextBlob analysis
    blob = TextBlob(text)
    textblob_polarity = blob.sentiment.polarity

    # Average both scores
    avg_score = (vader_compound + textblob_polarity) / 2

    # Classify sentiment
    if avg_score >= 0.05:
        sentiment = "Positive 😊"
    elif avg_score <= -0.05:
        sentiment = "Negative 😞"
    else:
        sentiment = "Neutral 😐"

    return sentiment, round(avg_score, 4), vader_scores