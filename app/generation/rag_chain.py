
from langchain_core.output_parsers import StrOutputParser

from app.generation.llm import get_llm
from app.generation.prompt import document_prompt
from app.retrieval.reranker import reranker
from app.memory.conversation import conversation_memory


llm = get_llm()

output_parser = StrOutputParser()


# LCEL generation chain
rag_chain = (
    document_prompt
    | llm
    | output_parser
)


def generate_answer(question: str, conversation_id: str, document_ids: list[str] | None = None):

    # 1. Retrieve previous conversation messages
    history = conversation_memory.get_history(conversation_id)

    # 2. Convert history into readable text
    chat_history = "\n".join(
        f"{message['role'].capitalize()}: {message['content']}"
        for message in history
    )

    # 3. Retrieve and rerank relevant document chunks
    documents = reranker.rerank(question, document_ids or None)

    # 4. Combine retrieved chunks into context
    context = "\n\n".join(
        document.page_content for document in documents
    )

    # 5. Generate the answer using context and history
    response = rag_chain.invoke({
        "context": context,
        "question": question,
        "chat_history": chat_history
    })

    # 6. Store the current user question
    conversation_memory.add_message(
        conversation_id,
        "user",
        question
    )

    # 7. Store the AI response
    conversation_memory.add_message(
        conversation_id,
        "assistant",
        response
    )

    return {
        "answer": response,
        "sources": [
            document.metadata for document in documents
        ],
        "conversation_id": conversation_id
    }
