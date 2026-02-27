import os
from crewai import Agent, Task, Crew
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-flash-latest",
    google_api_key=os.getenv("GOOGLE_API_KEY"),
    temperature=0.7
)

item_architect = Agent(
    role='Lead Game Data Architect',
    goal='Generate a structured JSON database of waste items for the game "Reconnection"',
    backstory='''You are an expert in environmental engineering and game balance. 
    You design item systems that represent the impact of human waste on the planet.''',
    llm=llm,
    verbose=True,
    allow_delegation=False
)

generate_json_task = Task(
    description='''Create a list of 15 unique waste items (3 per category).
    Categories: Textile, Plastic, Metal, Glass, and E-Waste.
    For each item, define: name, category, toxic_level (1-10), weight_kg, and description.
    Ensure the output is ONLY a valid JSON array.''',
    expected_output='A JSON formatted list of 15 items.',
    agent=item_architect,
    output_file='game/data/items_db.json'
)

crew = Crew(
    agents=[item_architect],
    tasks=[generate_json_task]
)

if __name__ == "__main__":
    print("### Generando Base de Datos de Ítems... ###")
    crew.kickoff()
    print("### ¡Éxito! Archivo guardado en game/data/items_db.json ###")