import os
import requests
from dotenv import load_dotenv

# Load API key from the specified .env file
# Note: In production, we'd use the local .env, but for this lab, we fetch from day5
load_dotenv("/Users/as-mac-1224/Documents/genai/data_pipeline/gen_ai/day5/.env")
api_key = os.getenv("GROQ_API_KEY")

def generate_api_code():
    url = "https://api.groq.com/openai/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    
    prompt = """
    Generate a production-ready FastAPI application for monitoring ETL pipelines in an Airline Reservation System.
    
    The application should include:
    1. /status: Returns the status (SUCCESS/FAILED/RUNNING) and last_run_time of pipelines: 'Passenger_Sync', 'Booking_ETL', 'Flight_Schedule_Update'.
    2. /alerts: Returns a list of recent failure alerts. Each alert should have a pipeline name, error message, and an AI-suggested 'remediation_step'.
    3. /metrics: Returns SLA metrics including 'data_freshness_index' (0-1), 'avg_latency_seconds', and 'throughput_records_per_sec'.
    
    Technical Requirements:
    - Use Pydantic for request/response schemas.
    - Include structured mock data to make the API functional immediately.
    - Add a root '/' endpoint with a welcome message.
    - Follow PEP8 standards and use clear docstrings.
    
    Provide ONLY the Python code for main.py. No markdown formatting.
    """
    
    data = {
        "model": "llama-3.1-8b-instant",
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.2
    }
    
    print("Calling Groq API to generate main.py...")
    response = requests.post(url, headers=headers, json=data)
    
    if response.status_code == 200:
        code = response.json()['choices'][0]['message']['content']
        # Remove markdown code blocks if present
        if code.startswith("```python"):
            code = code.replace("```python", "").replace("```", "").strip()
        elif code.startswith("```"):
            code = code.replace("```", "").strip()
            
        with open("main.py", "w") as f:
            f.write(code)
        print("Successfully generated main.py!")
    else:
        print(f"Error: {response.status_code}")
        print(response.text)

if __name__ == "__main__":
    generate_api_code()
