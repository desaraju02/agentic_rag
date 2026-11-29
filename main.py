from dotenv import load_dotenv
load_dotenv()

import os
from graph.graph import app

def main():
    print("Hello from agentic-rag-eden-marco!")
    print(app.invoke(input={"question":"what is agent 007?"}))


if __name__ == "__main__":
    main()
