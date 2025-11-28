import openai
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_text_splitters import CharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from gpt4all import GPT4All
import PyPDF2
import pandas as pd

# --- LOAD PDF DATA ---
pdf_file = "roadmap.pdf"
pdf_text = ""
with open(pdf_file, "rb") as f:
    reader = PyPDF2.PdfReader(f)
    for page in reader.pages:
        pdf_text += page.extract_text()

# Split PDF into chunks
text_splitter = CharacterTextSplitter(chunk_size=500, chunk_overlap=50)
pdf_chunks = text_splitter.split_text(pdf_text)

# --- MOCK DATABASE DATA ---
# In reality, replace this with your database query
data = pd.DataFrame({
    "topic": ["AI project", "ML roadmap", "Fintech steps"],
    "description": [
        "Start small with a clear AI problem...",
        "Learn Python, data science, then ML frameworks...",
        "Fintech projects often need regulatory knowledge..."
    ]
})
db_chunks = data['description'].tolist()

# Combine all chunks
all_chunks = pdf_chunks + db_chunks

# --- CREATE EMBEDDINGS AND VECTORSTORE ---
embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
vectorstore = FAISS.from_texts(all_chunks, embeddings)

local_llm = GPT4All(model_name="./models/ggml-gpt4all-j-v1.3-groovy.bin")

# --- FUNCTION TO QUERY CHATBOT ---
def ask_chatbot(user_query):
    # Retrieve top 3 relevant chunks
    docs = vectorstore.similarity_search(user_query, k=3)
    context = "\n".join([d.page_content for d in docs])

    # Query the local LLM
    prompt = f"Answer the question using ONLY the context below:\n\nContext:\n{context}\n\nQuestion:\n{user_query}\nAnswer:"
    answer = local_llm.generate(prompt)
    return answer

# --- TEST ---
query = "How do I start an AI project in fintech?"
print(ask_chatbot(query))
