from langchain_text_splitters import RecursiveCharacterTextSplitter
# from langchain_experimental.text_splitter import SemanticChunker
from langchain_huggingface import HuggingFaceEmbeddings

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)


def chunk_documents(documents, strategy="recursive"):

    if strategy == "recursive":

        splitter = RecursiveCharacterTextSplitter(
            chunk_size=500,
            chunk_overlap=5
        )

        return splitter.split_documents(documents)

    # elif strategy == "semantic":

    #     splitter = SemanticChunker(
    #         embeddings=embeddings, breakpoint_threshold_type="standard_deviation", breakpoint_threshold_amount=1)

    #     return splitter.split_documents(
    #         [doc.page_content for doc in documents]
    #     )

    else:
        raise ValueError(
            "Supported strategies: recursive, semantic"
        )
        

