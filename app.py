import streamlit as st
import time
from main import run_multi_agent_system

# Page config
st.set_page_config(
    page_title="Multi-Agent Fitness Coach",
    page_icon="🏋️",
    layout="wide"
)

# ---- HEADER ----
st.markdown(
    """
    <h1 style='text-align: center; color: #1F77B4;'>Multi-Agent Fitness System</h1>
    <p style='text-align: center; font-size: 18px; color: gray;'>
    Interactive dashboard for personalized beginner-friendly fitness plans
    </p>
    """,
    unsafe_allow_html=True 
)
st.write("---")
 
# ---- STEP 1: USER INPUT ----
st.markdown("### Step 1: Enter Your Fitness Goal")
user_query = st.text_input(
    "Describe your goal...",
    placeholder="e.g., I want to build upper body muscle as a beginner with no equipment."
)

# ---- STEP 2: AGENT PROGRESS & EXECUTION ----
if st.button("Generate My Plan"):

    if user_query:
        st.markdown("### Step 2: Agent Workflow Progress & Output")

        agents = ["Planner", "Fitness", "Nutrition", "Scheduler", "Evaluator" ]
        agent_outputs = {}

        # Create 2 columns: Progress & Output
        col_progress, col_output = st.columns([1, 2])

        progress_bars = {}
        output_boxes = {}

        with col_progress:
            st.markdown("#### Agents")
            for agent in agents:
                st.markdown(f"**{agent} Agent**")
                progress_bars[agent] = st.progress(0)

        with col_output:
            st.markdown("#### Agent Outputs")
            for agent in agents:
                output_boxes[agent] = st.empty()

        # ---- RUN AGENTS ----
        for agent in agents:
            # Simulate processing
            time.sleep(0.5)
            progress_bars[agent].progress(50)
            time.sleep(0.5)

            # Run actual logic
            results = run_multi_agent_system(user_query)
            if agent == "Planner":
                agent_outputs["plan"] = results['fitness']  # Planner placeholder output
                output_boxes[agent].info(agent_outputs["plan"])
            elif agent == "Fitness":
                agent_outputs["fitness"] = results['fitness']
                output_boxes[agent].info(agent_outputs["fitness"])
            elif agent == "Nutrition":
                agent_outputs["nutrition"] = results['nutrition']
                output_boxes[agent].info(agent_outputs["nutrition"])
            elif agent == "Scheduler":
                agent_outputs["scheduler"] = results['scheduler']
                output_boxes[agent].info(agent_outputs["scheduler"])
            elif agent == "Evaluator":
                agent_outputs["evaluator"] = results['evaluator']
                output_boxes[agent].info(agent_outputs["evaluator"])

            # Complete progress  
            progress_bars[agent].progress(100)

        st.success("All agents completed successfully! Your personalized plan is ready.")

        # ---- STEP 3: SUMMARY ----
        st.markdown("### Step 3: Summary")
        st.markdown(
            f"""
            <div style='background-color: #173928; padding: 20px; border-radius: 10px;'>
            <h4>Your Goal:</h4>
            <p>{user_query}</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    else:
        st.warning("Please enter a fitness goal first!")