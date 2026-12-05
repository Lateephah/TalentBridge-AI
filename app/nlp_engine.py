import re
import string

def clean_text(text: str) -> str:
    
    #Clean and normalise extracted document text.
    if not isinstance(text, str):
        return ""

    # Convert text to lowercase
    text = text.lower()

    # Remove URLs
    text = re.sub(r"https?://\S+|www\.\S+", " ", text)

    # Remove email addresses
    text = re.sub(r"\S+@\S+", " ", text)

    # Preserve punctuation that is meaningful in technical terminology
    punctuation_to_remove = string.punctuation

    for character in "+#./-":
        punctuation_to_remove = punctuation_to_remove.replace(
            character, ""
        )

    text = text.translate(
        str.maketrans(
            punctuation_to_remove,
            " " * len(punctuation_to_remove)
        )
    )

    # Remove extra whitespace and line breaks
    text = re.sub(r"\s+", " ", text).strip()

    return text


def tokenize_text(text: str) -> list[str]:
    
    #Split cleaned text into individual tokens.
    

    if not isinstance(text, str):
        return []
    return text.split()


def tokenize_text(text: str) -> list[str]:
    
    #Split cleaned text into individual tokens
    if not isinstance(text, str):
        return []
    return text.split()

