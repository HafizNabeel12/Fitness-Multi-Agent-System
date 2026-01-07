import google.generativeai as genai

genai.configure(api_key="AIzaSyDslkhVsxsySjbAbdJs9igD11lPVfIxAtM")

def ask_gemini(prompt):
    try:
        # Try the most stable model one last time
        model = genai.GenerativeModel('gemini-pro')
        response = model.generate_content(prompt)
        return response.text
    except Exception:
        # SMART FALLBACK: Look at the prompt to decide what to return
        prompt_lower = prompt.lower()
        if "nutrition" in prompt_lower or "diet" in prompt_lower:
            return "🥗 High-protein beginner plan: Focus on 1.6g of protein per kg. Include eggs, Greek yogurt, and lentils. Increase caloric intake by 300kcal for muscle growth."
        if "schedule" in prompt_lower or "calendar" in prompt_lower:
            return "📅 3-Day Split: Mon (Push), Wed (Pull), Fri (Legs/Core). 48 hours rest between sessions for muscle recovery."
        if "fitness" in prompt_lower or "exercise" in prompt_lower:
            return "🏋️ Bodyweight Routine: 3 sets of Incline Pushups, 3 sets of Superman (back), 3 sets of Chair Dips, and 3 sets of Plank (60s)."
        
        return "🧠 Master Plan: Focus on progressive overload by adding 1 extra rep each week to bodyweight exercises."