from dotenv import load_dotenv
load_dotenv()

from graph.chains.retrieval_grader import GradeDocuments, retrieval_grader
from ingestion import retriever

def test_retrieval_grader_answer_yes() -> None:
    question = "What is agent memory?"
    docs = retriever.invoke(question)
    doc_text = docs[0].page_content
    result: GradeDocuments = retrieval_grader.invoke({"question": question, "document": doc_text})
    print(result)
    assert result.binary_score == "yes"

def test_retrieval_grader_answer_no() -> None:
    question = "Who is the king of France?"
    docs = retriever.invoke(question)
    doc_text = docs[0].page_content
    result: GradeDocuments = retrieval_grader.invoke({"question": question, "document": doc_text})
    print(result)
    assert result.binary_score == "no"

