import streamlit as st
import time
from main import run_multi_agent_system # Ensure your main.py has a function that returns results

st.set_page_config(page_title="AI Fitness Coach", page_icon="💪")

st.title("💪 Multi-Agent Fitness System")
st.markdown("Build your custom muscle-building plan using specialized AI agents.")

# User Input
user_query = st.text_input("What is your fitness goal?", 
                          placeholder="e.g., I want to build upper body muscle as a beginner with no equipment.")

if st.button("Generate My Plan"):
    if user_query:
        with st.status("🚀 Agents are working...", expanded=True) as status:
            # 1. Planner
            st.write("🧠 **Planner Agent** is analyzing your goal...")
            time.sleep(1) # Visual effect for the demo
            
            # Here we call your actual logic
            # Ensure run_multi_agent_system returns a dictionary of results
            results = run_multi_agent_system(user_query)
            
            status.update(label="✅ Plan Generated!", state="complete", expanded=False)

        # UI Layout for Results
        col1, col2 = st.columns(2)
        
        with col1:
            with st.expander("🏋️ Exercise Routine", expanded=True):
                st.write(results.get('fitness', 'No data available'))
            
            with st.expander("🥗 Nutrition Guide", expanded=True):
                st.write(results.get('nutrition', 'No data available'))

        with col2:
            with st.expander("📅 Weekly Schedule", expanded=True):
                st.write(results.get('scheduler', 'No data available'))
                
            with st.expander("✅ Final Evaluation", expanded=True):
                st.write(results.get('evaluator', 'No data available'))
                
        st.success("Target: Upper Body Muscle Growth (No Equipment)")
    else:
        st.warning("Please enter a goal first!")