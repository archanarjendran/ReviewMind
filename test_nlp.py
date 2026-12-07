from analytics.preprocessing import preprocess_review

review = """
The PRODUCT quality is AMAZING!!!
I really love it, but delivery was too slow.
"""

result = preprocess_review(review)

print("\n========== REVIEWMIND NLP RESULTS ==========\n")

print("Original Review:")
print(result['original_text'])

print("\nCleaned Text:")
print(result['cleaned_text'])

print("\nTokens:")
print(result['tokens'])

print("\nAfter Stopword Removal:")
print(result['filtered_tokens'])

print("\nAfter Stemming:")
print(result['stemmed_words'])

print("\nAfter Lemmatization:")
print(result['lemmatized_words'])

print("\nFinal Processed Text:")
print(result['processed_text'])

print("\n============================================")