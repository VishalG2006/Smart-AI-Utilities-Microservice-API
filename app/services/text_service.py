import re


POSITIVE_WORDS = {
    "good",
    "great",
    "excellent",
    "amazing",
    "awesome",
    "love",
    "happy",
    "best",
    "wonderful",
    "fantastic",
    "useful"
}

NEGATIVE_WORDS = {
    "bad",
    "terrible",
    "awful",
    "hate",
    "worst",
    "poor",
    "horrible",
    "sad",
    "useless",
    "disappointing"
}


def analyze_text(text: str):
    # Find words in the text
    words = re.findall(r"\b\w+\b", text)

    # Count words
    word_count = len(words)

    # Calculate reading time
    reading_time = round(word_count / 200, 2)

    # Convert words to lowercase
    lowercase_words = [word.lower() for word in words]

    # Count positive and negative words
    positive_count = sum(
        word in POSITIVE_WORDS for word in lowercase_words
    )

    negative_count = sum(
        word in NEGATIVE_WORDS for word in lowercase_words
    )

    # Determine sentiment
    if positive_count > negative_count:
        sentiment = "positive"
    elif negative_count > positive_count:
        sentiment = "negative"
    else:
        sentiment = "neutral"

    return {
        "word_count": word_count,
        "reading_time_minutes": reading_time,
        "sentiment": sentiment
    }