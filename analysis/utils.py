import pandas as pd
import numpy as np
import re

# Load dataset
data = pd.read_csv("analysis/data/hiv_sentiment.csv")

# Clean text
def clean_text(text):
    text = text.lower()
    text = re.sub(r"[^a-z\s]", "", text)
    return text

data["cleaned"] = data["text"].apply(clean_text)

# Define simple keywords
positive_words = ["help", "healthy", "support", "love", "respect", "reduce"]
negative_words = ["stigma", "discrimination", "problem", "shortage", "barrier"]

def rule_based_sentiment(text):
    score = 0
    for word in text.split():
        if word in positive_words:
            score += 1
        elif word in negative_words:
            score -= 1
    if score > 0:
        return "positive"
    elif score < 0:
        return "negative"
    else:
        return "neutral"
