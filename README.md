
# Chat_bot
Simple Chatbot using TF-IDF and Cosine Similarity
What is this?
A minimalistic chatbot built using Python that answers queries based on a predefined text corpus (chatbot.txt).
It uses NLP techniques (tokenization, lemmatization), TF-IDF vectorization, and cosine similarity to find the best matching response from the corpus.

How it works
Loads a text file as the knowledge base.

Preprocesses text (tokenize sentences and words, lemmatize, remove punctuation).

Matches user input against sentences using TF-IDF and cosine similarity.

Responds with the closest matching sentence or fallback message if no match is found.

Supports simple hard-coded custom responses for certain questions and greetings.

Usage
Run the script and start typing your queries.

Type Bye! to exit.

You can say “thanks” or “thank you” to end politely.

The bot handles greetings and some specific questions with preset answers.
