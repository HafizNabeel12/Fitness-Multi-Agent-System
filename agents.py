from gemini_client import ask_gemini

class PlannerAgent:
    def run(self, user_goal):
        prompt = f"""
        You are a Planner AI.
        Break the user's goal into workout, diet, and schedule tasks.

        User Goal: {user_goal}
        """
        return ask_gemini(prompt)


class FitnessAgent:
    def run(self, plan):
        prompt = f"""
        You are a Fitness Coach AI.
        Create a beginner upper-body workout with no equipment.

        Plan: {plan}
        """
        return ask_gemini(prompt)


class NutritionAgent:
    def run(self, plan):
        prompt = f"""
        You are a Nutrition Expert AI.
        Suggest a muscle-building diet for a beginner.

        Plan: {plan}
        """
        return ask_gemini(prompt)


class SchedulerAgent:
    def run(self, workout, diet):
        prompt = f"""
        You are a Scheduler AI.
        Make a 7-day routine combining workout and diet.

        Workout: {workout}
        Diet: {diet}
        """
        return ask_gemini(prompt)


class EvaluatorAgent:
    def run(self, schedule):
        prompt = f"""
        You are a Safety Evaluator AI.
        Check if this plan is safe and realistic for a beginner.

        Plan: {schedule}
        """
        return ask_gemini(prompt)
