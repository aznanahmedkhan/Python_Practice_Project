from openai import OpenAI

client = OpenAI()

question = input("Enter your question: ")

response = client.responses.create(

    model="gpt-6-luna",

    input=question

)

print("\nAI Answer:")

print(response.output_text)