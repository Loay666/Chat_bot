import random
import string
import warnings
import nltk
from nltk.stem import WordNetLemmatizer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

warnings.filterwarnings('ignore')

# Download required NLTK resources if missing(remove # mark to download it)
#required_resources = ['punkt', 'wordnet']
#for resource in required_resources:
 #   try:
  #      nltk.data.find(f"tokenizers/{resource}" if resource == 'punkt' else f"corpora/{resource}")
   # except LookupError:
    #    nltk.download(resource)

# Read the chatbot corpus file
with open('chatbot.txt','r', encoding='utf8', errors='ignore') as fin:
    raw = fin.read().lower()

# Tokenization
sent_tokens = nltk.sent_tokenize(raw)  # converts to list of sentences
word_tokens = nltk.word_tokenize(raw)  # converts to list of words

# Preprocessing
lemmer = WordNetLemmatizer()
def LemTokens(tokens):
    return [lemmer.lemmatize(token) for token in tokens]

remove_punct_dict = dict((ord(punct), None) for punct in string.punctuation)
def LemNormalize(text):
    return LemTokens(nltk.word_tokenize(text.lower().translate(remove_punct_dict)))

# Greetings inputs and responses
GREETING_INPUTS = ("hello", "hi", "greetings", "sup", "what's up","hey",)
GREETING_RESPONSES = ["hi", "hey", "*nods*", "hi there", "hello", "I am glad! You are talking to me"]

# Check for greetings
def greeting(sentence):
    """If user's input is a greeting, return a greeting response"""
    for word in sentence.split():
        if word.lower() in GREETING_INPUTS:
            return random.choice(GREETING_RESPONSES)

#responses for common questions
def custom_response(user_response):
    user_response = user_response.lower()
    if "who created you" in user_response:
        return "Loay Mohamed Abdelfatah Mohamed Kamel created me."
    elif "what is your name" in user_response:
        return "My name is Robo."
    elif "tell me about loay" in user_response:
        return "Loay is a 19-year-old computer science student passionate about AI and cybersecurity."
    elif "who are you" in user_response:
        return "I am Robo, a chatbot created by Loay."
    elif "how are you" in user_response:
        return "Iam fine, Thanks!."
    elif "what can you do" in user_response:
        return "I can chat with you and answer questions about Loay and chatbots."
    return None

# Generate response using TF-IDF and cosine similarity
def response(user_response):
    robo_response = ''
    sent_tokens.append(user_response)
    TfidfVec = TfidfVectorizer(tokenizer=LemNormalize, stop_words='english')
    tfidf = TfidfVec.fit_transform(sent_tokens)
    vals = cosine_similarity(tfidf[-1], tfidf)
    idx = vals.argsort()[0][-2]
    flat = vals.flatten()
    flat.sort()
    req_tfidf = flat[-2]
    if req_tfidf == 0:
        robo_response = robo_response + "I am sorry! I don't understand you"
        sent_tokens.remove(user_response)
        return robo_response
    else:
        robo_response = robo_response + sent_tokens[idx]
        sent_tokens.remove(user_response)
        return robo_response

# Main chatbot loop
flag = True
print("ROBO: My name is Robo. I will answer your queries about Chatbots. If you want to exit, type Bye!")
while flag:
    user_response = input()
    user_response = user_response.lower()
    if user_response != 'bye':
        if user_response == 'thanks' or user_response == 'thank you':
            flag = False
            print("ROBO: You are welcome..")
        else:
            resp = custom_response(user_response)
            if resp:
                print("ROBO: " + resp)
            elif greeting(user_response) is not None:
                print("ROBO: " + greeting(user_response))
            else:
                print("ROBO: ", end="")
                print(response(user_response))
    else:
        flag = False
        print("ROBO: Bye! take care..")