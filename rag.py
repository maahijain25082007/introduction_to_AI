# import pandas as pd
# from ollama import chat
# from sklearn.feature_extraction.text import TfidfVectorizer
# from sklearn.metrics.pairwise import cosine_similarity


# def answer_question(q):

#     df = pd.read_csv("kumbhmitra_dataset.csv").fillna("")

#     docs = (
#         "Category: " + df["category"].astype(str)
#         + "\nQuestion: " + df["question"].astype(str)
#         + "\nAnswer: " + df["answer"].astype(str)
#     ).tolist()

#     v = TfidfVectorizer()
#     X = v.fit_transform(docs + [q])

#     scores = cosine_similarity(X[-1], X[:-1]).flatten()

#     ids = scores.argsort()[-3:][::-1]

#     context = "\n".join(
#         docs[i] for i in ids if scores[i] >= 0.10
#     )

#     if not context:
#         return "No matching records found.", ""

#     prompt = f"""You are KumbhMitra, an assistant that answers questions about Kumbh Mela.

# Answer the user's question using only the information in the provided records.
# If the records do not contain the answer, clearly say that the information is not available in your dataset.
# Do not invent facts or dates.

# Records:
# {context}

# User question: {q}
# Answer:"""

#     answer = chat(
#         model="gemma3:1b",
#         messages=[{"role": "user", "content": prompt}]
#     )

#     return answer.message.content, context


import pandas as pd
from ollama import chat
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def answer_question(q):

    q = q.strip()

    if not q:
        return "Please enter a question.", ""

    # STEP 1: Handle greetings

    greetings = ["hi", "hii", "hello", "hey", "good morning",
                 "good afternoon", "good evening"]

    if q.lower().strip("!.,? ") in greetings:
        return "Hello! Welcome to KumbhMitra. I am here to help you learn about Kumbh Mela. What would you like to know?", ""

    # STEP 2: Handle identity questions

    identity_questions = ["who are you", "what are you", "introduce yourself"]

    if q.lower().strip("!?. ") in identity_questions:
        return "I am KumbhMitra, your information assistant for Kumbh Mela. I can help you explore its history, significance, rituals, bathing dates and traditions.", ""

    # STEP 3: Load CSV dataset

    df = pd.read_csv("kumbhmitra_dataset.csv").fillna("")

    docs = (
        "Category: " + df["category"].astype(str)
        + "\nQuestion: " + df["question"].astype(str)
        + "\nAnswer: " + df["answer"].astype(str)
    ).tolist()

    # STEP 4: Retrieve relevant records

    v = TfidfVectorizer()
    X = v.fit_transform(docs + [q])

    scores = cosine_similarity(X[-1], X[:-1]).flatten()

    ids = scores.argsort()[-3:][::-1]

    # Check relevance

    if len(scores) == 0 or max(scores) < 0.10:
        return "I am KumbhMitra, and I specialize in Kumbh Mela information. I couldn't find relevant information about this in my current dataset. Please ask me something related to Kumbh Mela.", ""

    context = "\n".join(
        docs[i] for i in ids if scores[i] >= 0.10
    )

    if not context:
        return "I couldn't find relevant information in my dataset. Please try another Kumbh Mela-related question.", ""

    # STEP 5: Generate answer using Ollama

    prompt = f"""You are KumbhMitra, an assistant that answers questions about Kumbh Mela.

Answer the user's question using only the information in the provided records.
If the records do not contain the answer, clearly say that the information is not available in your dataset.
Do not invent facts or dates.
Give clear, simple and conversational answers.

Records:
{context}

User question: {q}

Answer:"""

    answer = chat(
        model="gemma3:1b",
        messages=[{"role": "user", "content": prompt}]
    )

    return answer.message.content, context
