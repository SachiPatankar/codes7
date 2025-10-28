import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

nltk.download('stopwords')
nltk.download('punkt')
       
def remove_stopwords_from_paragraph(paragraph: str) -> str:
    """
    Removes stop words from a text paragraph.

    Args:
        paragraph: The input string paragraph.

    Returns:
        A string with stop words and punctuation removed.
    """
    # Load the set of English stop words
    stop_words = set(stopwords.words('english'))
    
    # Tokenize the paragraph into words
    tokens = word_tokenize(paragraph)
    
    # Filter out stop words and punctuation
    filtered_words = []
    for word in tokens:
        word_low = word.lower()
        if word.isalpha() and word_low not in stop_words:
            filtered_words.append(word)
            
    # Join the filtered words back into a single string
    return ' '.join(filtered_words)

# --- Example Usage ---
if __name__ == "__main__":
    
    # Ensure NLTK data is ready
    
    sample_paragraph = (
        "This is a sample paragraph demonstrating the removal of stop words. "
        "NLTK, which stands for Natural Language Toolkit, is a very useful "
        "library in Python for tasks like this. We will see how 'a', 'the', "
        "'is', and 'in' are all removed."
    )

    print("--- Original Paragraph ---")
    print(sample_paragraph)
    
    filtered_text = remove_stopwords_from_paragraph(sample_paragraph)
    
    print("\n--- Paragraph After Stop Word Removal ---")
    print(filtered_text)