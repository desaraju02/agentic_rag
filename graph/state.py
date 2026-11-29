from typing import List, TypedDict

class GraphState(TypedDict):
    """
        Represents the state of our Graph
        Attributes:
            question: question
            generation: LLM generation
            documents: list of documents
            web_search: whether to do web search
    """

    question:str
    generation: str
    documents: List[str]
    web_search:bool