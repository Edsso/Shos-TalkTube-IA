import os
from langchain_groq import ChatGroq                                     # pip install langchain-groq
from langchain_core.prompts import ChatPromptTemplate                   # pip install langchain
from langchain_community.document_loaders import YoutubeLoader          # pip install langchain-community
                                                                        # pip install youtube_transcript_api

api_key = "" # Substitua pelo sua chave de API Groq | https://console.groq.com/keys
os.environ["GROQ_API_KEY"] = api_key

chat = ChatGroq(model="llama-3.1-8b-instant") # no model, você pode usar outras opções como: "llama-3-8b-instant", "gpt-4-32k-instant", entre outros vendo atráves do Groq.

def respose_groq(messages, document):
    system_message = """Você é um assistente de IA chamado Shos. Você utiliza as seguintes informações para formular as suas respostas: {informacoes}."""
    model_messages = [("system", system_message)]
    model_messages += messages
    template = ChatPromptTemplate.from_messages(model_messages)
    chain = template | chat
    return chain.invoke({"informacoes": document}).content

#===============================================================

def load_youtube():
    url_youtube = input("Digite a URL do vídeo do YouTube: ")
    loader = YoutubeLoader.from_youtube_url(url_youtube, language="pt")
    list_documents = loader.load()
    document = ""
    for doc in list_documents:
        document = document + doc.page_content
    return document

#===============================================================
    
print("Bem vindo ao chat com Shos! (Digite 'x' para sair!)\n\n")

document = load_youtube()

messages = []
while True:
    question = input("Usuário: ")
    if question.lower() in ["x"]:
        break
    messages.append(("user", question))
    respose = respose_groq(messages, document)
    messages.append(("assistant", respose))
    print(f"Groq: {respose}\n")

print("Sessão encerrada. Até logo!")