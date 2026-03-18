# Text Sentiment Analyzer

A Python-based AI application that analyzes the sentiment of text
and classifies it as Positive, Negative, or Neutral.
Built as part of the SoftGrowTech Internship - Task 2.

---

## About the Project

This project is a Text Sentiment Analyzer that uses Natural Language
Processing (NLP) techniques to analyze the emotional tone of any
given text. The application supports multiple languages and provides
a user-friendly graphical interface.

---

## Features

- Accepts user input text through a graphical interface
- Analyzes sentiment using two NLP tools together for better accuracy
- Classifies text as Positive, Negative or Neutral
- Displays overall sentiment score (-1.0 to +1.0)
- Displays detailed VADER score breakdown
- Color coded results (green, red, orange)
- Supports English, Bengali, Hindi and 100+ languages
- Beautiful floral background GUI
- Hover effect on Analyze button
- Press Enter key to trigger analysis

---

## NLP Techniques Used

- Tokenization — breaking text into individual words
- Lexicon based sentiment analysis — VADER dictionary of 7500+ words
- Negation handling — understands "not good" as negative
- Emphasis detection — understands CAPS and punctuation
- Part of speech tagging — identifies nouns, verbs, adjectives
- Polarity detection — measures positive or negative score
- Subjectivity detection — measures opinion vs factual text

---

## Libraries Used

- NLTK — Natural Language Toolkit for NLP processing
- TextBlob — Simple NLP library for polarity detection
- VADER — Sentiment analysis tool inside NLTK
- deep-translator — For multilingual translation support
- Tkinter — For building the graphical user interface
- Pillow — For background image support

---

## How to Install and Run

1. Clone the repository:
```
git clone https://github.com/deepsikhadas23032005/SoftGrowTech_Text_Sentiment_Analyzer
```

2. Install required libraries:
```
pip install -r requirements.txt
```

3. Run the application:
```
python main.py
```

---

## Project Structure
```
SoftGrowTech_Text_Sentiment_Analyzer/
├── background.png            # Background image for GUI
├── sentiment_analyzer.py     # Core NLP sentiment analysis logic
├── main.py                   # Graphical User Interface (GUI)
├── requirements.txt          # Required Python libraries
└── README.md                 # Project documentation
```

---

## How It Works

1. User enters any text in the input box
2. Text is automatically translated to English if needed
3. VADER analyzes the text and gives a compound score
4. TextBlob analyzes the text and gives a polarity score
5. Both scores are averaged for better accuracy
6. Result is classified as Positive, Negative or Neutral
7. Result is displayed with color coding

---

## Limitations

- Mixed emotion sentences may not be classified accurately
- Sarcasm and irony are not detected
- Romanized Bengali (Bengali written in English letters)
  is not supported — please use Bengali script instead
- Requires internet connection for non-English language translation
- Best results with clearly positive or negative text

---

## Future Enhancements

- Add offline translation support using argostranslate
- Improve sarcasm and irony detection
- Add audio input support
- Build a web version using Flask
- Add support for Romanized Bengali

---

## Developer

- Name: Deepsikha Das
- Internship: SoftGrowTech — Artificial Intelligence Track
- Task: Task 2 — Project 1 (Text Sentiment Analyzer)

---

## Contact

- WhatsApp: 7839686310
- Email: info.softgrowtech@gmail.com
```

