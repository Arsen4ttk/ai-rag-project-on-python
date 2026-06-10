from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
import os
import tempfile

from app.core.config import settings


class RAGService:
    def __init__(self):
        self.embeddings = HuggingFaceEmbeddings(model_name=settings.EMBEDDING_MODEL)

        self.vectorstore = Chroma(
            embedding_function=self.embeddings,
            persist_directory=settings.CHROMA_PERSIST_DIR
        )

        self.llm = ChatGroq(
            temperature=0,
            groq_api_key=settings.GROQ_API_KEY,
            model_name="llama-3.1-8b-instant"
        ) if settings.GROQ_API_KEY else None

    def ingest_text_file(self, content: bytes) -> int:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".txt") as tmp_file:
            tmp_file.write(content)
            tmp_path = tmp_file.name

        try:
            loader = TextLoader(tmp_path, encoding='utf-8')
            documents = loader.load()

            text_splitter = RecursiveCharacterTextSplitter(
                chunk_size=500,
                chunk_overlap=50
            )
            chunks = text_splitter.split_documents(documents)

            self.vectorstore.add_documents(chunks)
            self.vectorstore.persist()
            return len(chunks)
        finally:
            os.remove(tmp_path)

    def ask_question(self, query: str) -> tuple[str, list[str]]:
        if not self.llm:
            return "The API key has not been configured. Please check the .env file", []

        retriever = self.vectorstore.as_retriever(search_kwargs={"k": 3})
        docs = retriever.invoke(query)

        context_text = "\n\n---\n\n".join([doc.page_content for doc in docs])
        sources = [doc.page_content for doc in docs]

        prompt_template = ChatPromptTemplate.from_template("""
        Answer the user's question using only the provided context.
        If the answer isn't in the context, say that you don't know.

        Context:
        {context}

        Question: {question}
        """)

        chain = prompt_template | self.llm
        response = chain.invoke({"context": context_text, "question": query})

        return response.content, sources


rag_service = RAGService()