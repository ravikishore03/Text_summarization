import nltk

nltk.download('punkt')
nltk.download('stopwords')
nltk.download('punkt_tab')

 # Explicitly downloading punkt_tab
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize, sent_tokenize

text = """Artificial Intelligence is transforming industries.
It is used in healthcare, education, and finance.
AI improves efficiency and accuracy."""

sentences = sent_tokenize(text)

words = word_tokenize(text.lower())

stop_words = set(stopwords.words("english"))
word_freq = {}

for word in words:
    if word.isalnum() and word not in stop_words:
        word_freq[word] = word_freq.get(word, 0) + 1

sentence_scores = {}
for sent in sentences:
    for word in word_tokenize(sent.lower()):
        if word in word_freq:
            sentence_scores[sent] = sentence_scores.get(sent, 0) + word_freq[word]
summary = max(sentence_scores, key=sentence_scores.get)

print("Summary:", summary)