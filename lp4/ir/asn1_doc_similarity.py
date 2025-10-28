import re
import math
from collections import Counter
import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer

nltk.download('stopwords')
STOP_WORDS = set(stopwords.words('english'))
   
stemmer = PorterStemmer()


def preprocess(text: str) -> list[str]:
    """
    Preprocesses a text string:
    1. Converts to lowercase.
    2. Tokenizes (splits into words) using NLTK.
    3. Removes stop words using NLTK.
    4. Stems words using PorterStemmer.
    Returns a list of significant, stemmed words.
    """
    # Convert to lowercase
    text_low = text.lower()
    
    # 2. Tokenize using NLTK
    tokens = word_tokenize(text_low)
    
    # 3. Filter out stop words and non-alphabetic tokens
    significant_words = [
        word for word in tokens 
        if word.isalpha() and word not in STOP_WORDS
    ]
    
    # 4. Stem the words
    stemmed_words = [stemmer.stem(word) for word in significant_words]
    
    return stemmed_words

def compute_cosine_similarity(doc1: str, doc2: str) -> float:
    """
    Computes the cosine similarity between two text documents.
    """
    
    # 1. Preprocess both documents
    tokens1 = preprocess(doc1)
    tokens2 = preprocess(doc2)
    
    # You can print these to see the effect of preprocessing:
    # print(f"Doc 1 Tokens: {tokens1}")
    # print(f"Doc 2 Tokens: {tokens2}")

    # 2. Create word frequency counters (Term Frequency) for each document
    # This acts as a "sparse vector"
    word_counts1 = Counter(tokens1)
    word_counts2 = Counter(tokens2)
    
    # You can print these to see the word counts:
    # print(f"Doc 1 Counts: {word_counts1}")
    # print(f"Doc 2 Counts: {word_counts2}")

    # 3. Get the combined vocabulary (all unique words from both docs)
    # This defines the dimensions of our vector space
    vocabulary = set(word_counts1.keys()).union(set(word_counts2.keys()))
    
    # 4. Create "dense" vectors based on the combined vocabulary
    # We must iterate through the vocabulary in a consistent order
    vec1 = []
    vec2 = []
    
    dot_product = 0.0
    magnitude1 = 0.0
    magnitude2 = 0.0

    for word in vocabulary:
        # Get the count for this word from each document (default to 0)
        count1 = word_counts1.get(word, 0)
        count2 = word_counts2.get(word, 0)
        
        # Add to our dense vectors (optional, we can compute directly)
        vec1.append(count1)
        vec2.append(count2)
        
        # 5. Calculate dot product and magnitudes "on the fly"
        # This is more efficient than building the full vectors first
        
        # Add to the dot product
        dot_product += count1 * count2
        
        # Add to the sum of squares for each vector's magnitude
        magnitude1 += count1 ** 2
        magnitude2 += count2 ** 2

    # Finalize the magnitudes by taking the square root
    mag1_final = math.sqrt(magnitude1)
    mag2_final = math.sqrt(magnitude2)

    # 6. Calculate Cosine Similarity
    # sim = (vec1 . vec2) / (||vec1|| * ||vec2||)
    
    if mag1_final == 0 or mag2_final == 0:
        # Handle case where one or both documents are empty
        # or contain only stop words
        return 0.0
    else:
        similarity = dot_product / (mag1_final * mag2_final)
        return similarity

# --- Example Usage ---
if __name__ == "__main__":
    

    # Example 1: Similar documents
    doc_A = "The cat sat on the mat. The dog played in the garden."
    doc_B = "A furry cat was sitting on a soft mat."
    
    similarity_AB = compute_cosine_similarity(doc_A, doc_B)
    print(f"--- Example 1: Similar Documents ---")
    print(f"Document A: '{doc_A}'")
    print(f"Document B: '{doc_B}'")
    print(f"Similarity Score: {similarity_AB:.4f}")
    print("-" * 30)

    # Example 2: Dissimilar documents
    doc_C = "Python is a powerful programming language."
    doc_D = "The recipe calls for flour, sugar, and eggs."

    similarity_CD = compute_cosine_similarity(doc_C, doc_D)
    print(f"--- Example 2: Dissimilar Documents ---")
    print(f"Document C: '{doc_C}'")
    print(f"Document D: '{doc_D}'")
    print(f"Similarity Score: {similarity_CD:.4f}")
    print("-" * 30)
