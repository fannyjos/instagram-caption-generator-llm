from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Load API key
load_dotenv()

# Create model
llm = ChatGroq(
    model="openai/gpt-oss-20b", temperature = 0.7
)

# Prompt template
prompt = PromptTemplate(
    input_variables=["description", "mood"],
    template="""
Generate 5 smart Instagram captions.

Photo Description: {description}
Mood: {mood}

Make them trendy and attractive.
"""
)

# Output parser
parser = StrOutputParser()

# Create chain
chain = prompt | llm | parser

# User input
description = input("Enter photo description: ")
mood = input("Enter mood: ")

# Invoke chain
result = chain.invoke({
    "description": description,
    "mood": mood
})

# Print output
print("\nGenerated Captions:\n")
print(result)