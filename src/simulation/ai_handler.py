# src/simulation/ai_handler.py

import os
import google.generativeai as genai
from src.simulation.data import SYSTEM_PROMPT, SIMULATED_RESPONSES

def setup_ai_model():
    """Initializes and returns the AI model instance."""
    try:
        api_key = os.getenv("GOOGLE_API_KEY")
        if not api_key:
            raise ValueError("Google API Key not found. Please check your .env file.")
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel('gemini-pro')
        return model
    except Exception as e:
        print(f"Error initializing AI model: {e}")
        return None

def get_ai_decision(model, phase, use_real_api=False):
    """
    Gets a decision from the AI.
    Defaults to using simulated data for speed and cost-efficiency.
    """
    phase_data = SIMULATED_RESPONSES.get(phase, {})
    
    if not use_real_api:
        return phase_data.get("ai_response", "Simulation data for this phase not found.")

    if model is None:
        return "ERROR: AI model is not initialized."

    city_data_str = str(phase_data.get("data", {}))
    full_prompt = SYSTEM_PROMPT + f"\n\nCURRENT SITUATION: {phase_data.get('title', '')}\nDATA: {city_data_str}"
    
    try:
        response = model.generate_content(full_prompt)
        return response.text
    except Exception as e:
        return f"ERROR calling API: {e}"
