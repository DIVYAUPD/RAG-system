from langchain_text_splitters import RecursiveCharacterTextSplitter

def split_documents(documents):

    # Create text splitter
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        add_start_index=True
    )

    # Split documents
    splits = text_splitter.split_documents(documents)

    return splits
