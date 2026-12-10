
import nltk
from nltk.corpus import brown

# Download Brown Corpus
nltk.download('brown')

# Load all words
words = brown.words()

print("First 5 Words:")
print(words[:5])

# Load all sentences
sentences = brown.sents()

print("\nFirst 5 Sentences:")

# Display sentences
for i, sentence in enumerate(sentences[:5], start=1):
    print(f"\nSentence {i}:")
    print(sentence)

    # Convert list of words into a single string
    print("Joined Sentence:", " ".join(sentence))


# terms explained
'''
Function	                        Purpose
nltk.download('brown')	        Downloads Brown Corpus.
brown.words()	                Returns all words.
brown.sents()	                Returns all sentences.
words[:5]	                    Displays first 5 words.
sentences[:5]	                Selects first 5 sentences.
" ".join(sentence)	            Joins words into a complete sentence.
enumerate()	                    Displays sentence numbers.
'''