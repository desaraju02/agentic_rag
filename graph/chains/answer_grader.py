from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel, Field
from langchain_core.runnables import RunnableSequence
from langchain_openai import ChatOpenAI

class GradeAnswer(BaseModel):

    binary_score: bool = Field(
        description="Answer addresses the question, 'yes' or 'no'"
    )

llm = ChatOpenAI(model="gpt-5")
structured_llm_grader = llm.with_structured_output(GradeAnswer)

system = """You are a grader assessing whether an answer addresses / resolves a question \n
    Give a binary score 'yes' or 'no'. Yes' means that the answer resolves the question."""

answer_grade_prompt = ChatPromptTemplate.from_messages(
    [
        ("system", system),
        ("human", "User Question: {question}\n\n LLM Generation: {generation}"),
    ]
)

answer_grader: RunnableSequence = answer_grade_prompt | structured_llm_grader