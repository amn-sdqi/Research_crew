# from crewai.tools import tool
# from langchain_community.document_loaders import PyPDFLoader
# from langchain_text_splitters import RecursiveCharacterTextSplitter
# from langchain_huggingface import HuggingFaceEmbeddings
# from langchain_community.vectorstores import FAISS
# from langchain_community.utilities.wikipedia import WikipediaAPIWrapper
# from langchain_community.tools import WikipediaQueryRun





# @tool
# def wiki_tool(query: str) -> str:
#     """Search factual and historical information from Wikipedia."""
#     return WikipediaQueryRun(api_wrapper=WikipediaAPIWrapper(wiki_client=any)).run(
#         query
#     )


# @tool
# def pdf_summary_tool(query: str, file_path: str) -> str:
#     """Summarize a user-provided PDF file using semantic search based on the query."""
#     try:
#         loader = PyPDFLoader(file_path)
#         documents = loader.load()

#         splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
#         chunks = splitter.split_documents(documents)

#         embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
#         vector_store = FAISS.from_documents(chunks, embeddings)

#         retriever = vector_store.as_retriever(search_kwargs={"k": 4})
#         results = retriever.invoke(query)

#         return "\n\n".join([doc.page_content for doc in results])
#     except Exception as e:
#         return f"[Error] PDF processing failed: {e}"
