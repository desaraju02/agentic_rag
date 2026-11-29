from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel, Field
from langchain_core.runnables import RunnableSequence
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model='gpt-5')

class GradeHallucinations(BaseModel):
    """
        Binary score for hallucination present in the generated answer
    """
    binary_score: bool = Field(
        description="Answer is grounded in the facts, 'yes' or 'no'"
    )


structured_llm_grader = llm.with_structured_output(GradeHallucinations)

system = """
    You are a grader assessing whether an LLM generation is grounded in / supported by a set of relevant documents or retrieved facts
    and not a hallucination.
    Give a binary score 'yes' or 'no'. 'Yes' means that the answer is grounded in / supported by the set of facts.
    'No' means that the answer is a hallucination.
"""

hallunciation_prompt = ChatPromptTemplate.from_messages(
    [
        ("system", system),
        ("human", "Set of facts: \n\n{documents}\n\n LLM Generation: {generation}"),
    ]
)

hallucination_grader: RunnableSequence = hallunciation_prompt | structured_llm_grader
