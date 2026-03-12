import os
import zlib
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from vendi_score import vendi

def audit_math_data(file_path, special_token="<|endoftext|>"):
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read().replace(special_token, "")
        lines = [line.strip() for line in content.split('\n') if len(line.strip()) > 5]

    if not lines:
        print("No valid data found.")
        return

    print(f"--- Statistics for: {os.path.basename(file_path)} ---")
    print(f"Total Samples: {len(lines)}")

    # 1. Manual Diversity Calculation (Replacing the buggy ngram_vendi_score)
    # We use TF-IDF to represent the math problems as vectors
    vectorizer = TfidfVectorizer(ngram_range=(1, 2), token_pattern=r'(?u)\b\w+\b|[\+\-\*\/\=\^\(\)\[\]]')
    X = vectorizer.fit_transform(lines)
    
    # Calculate Similarity Matrix: (X * X_transpose)
    # We convert to dense array safely here
    similarity_matrix = (X @ X.T).toarray()
    
    # Get Vendi Score from the similarity matrix
    vs = vendi.score_K(similarity_matrix)
    print(f"Vendi Score (Diversity): {vs:.2f} {vs/len(lines)*100:.1f}%")

    # 2. Redundancy (Compression)
    original_bytes = "\n".join(lines).encode('utf-8')
    ratio = len(original_bytes) / len(zlib.compress(original_bytes))
    print(f"Compression Ratio: {ratio:.2f}x")

audit_math_data("out.txt")