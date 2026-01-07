from agents import (
    PlannerAgent,
    FitnessAgent,
    NutritionAgent,
    SchedulerAgent,
    EvaluatorAgent
)

def run_multi_agent_system(user_input):
    print("\n==============================")
    print("USER GOAL:", user_input)
    print("==============================")

    planner = PlannerAgent()
    plan = planner.run(user_input)
    print("\n🧠 Planner Agent Output:\n", plan)

    fitness = FitnessAgent()
    workout = fitness.run(plan)
    print("\n🏋️ Fitness Agent Output:\n", workout)

    nutrition = NutritionAgent()
    diet = nutrition.run(plan)
    print("\n🥗 Nutrition Agent Output:\n", diet)

    scheduler = SchedulerAgent()
    schedule = scheduler.run(workout, diet)
    print("\n📅 Scheduler Agent Output:\n", schedule)

    evaluator = EvaluatorAgent()
    final_result = evaluator.run(schedule)
    print("\n✅ Evaluator Agent (Final Plan):\n", final_result)
    
    # Return results as expected by app.py
    return {
        'fitness': workout,
        'nutrition': diet,
        'scheduler': schedule,
        'evaluator': final_result
    }


if __name__ == "__main__":
    user_query = "I want to build muscle in my upper body. I'm a beginner and don't have equipment."
    run_multi_agent_system(user_query)
