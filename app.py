import streamlit as st
import google.generativeai as genai

# --- CONFIGURATION ---
# Replace 'YOUR_GEMINI_API_KEY' with your actual key from Google AI Studio
# In a real GitHub repo, you'd use st.secrets for safety!
GEMINI_API_KEY = "YOUR_GEMINI_API_KEY"
genai.configure(api_key=GEMINI_API_KEY)

# --- APP INTERFACE ---
st.set_page_config(page_title="AI Study Helper", page_icon="📚")
st.title("📚 AI Study Helper")
st.markdown("Developed for GDG TechSprint - Powered by Google Gemini")

# Sidebar for Study Tracker (Requirement 4)
st.sidebar.header("🗓️ Daily Study Tracker")
task1 = st.sidebar.checkbox("Read Explanation")
task2 = st.sidebar.checkbox("Review Key Points")
task3 = st.sidebar.checkbox("Complete MCQs")

# Simple Progress Logic (Requirement 6)
done_count = sum([task1, task2, task3])
if done_count == 3:
    st.sidebar.success("🔥 Amazing! You've crushed your goals today!")
elif done_count > 0:
    st.sidebar.info("🚀 Keep going! You're making great progress.")
else:
    st.sidebar.write("Start a task to see your motivational reward!")

# --- MAIN INPUT ---
topic = st.text_input("What topic do you want to study today?", placeholder="e.g., Photosynthesis, Python Loops, Black Holes")

if st.button("Generate Study Plan"):
    if not topic:
        st.warning("Please enter a topic first!")
    else:
        # Initialize the Gemini Model
        model = genai.GenerativeModel('gemini-1.5-flash')
        
        with st.spinner("AI is preparing your study materials..."):
            # Constructing the prompt for the AI
            prompt = f"""
            Act as a friendly tutor. For the topic '{topic}', provide:
            1. A clear and simple explanation.
            2. 5 key bullet points.
            3. Exactly 5 multiple-choice questions (MCQs) with answers at the bottom.
            4. A simple 7-day weekly study routine planner for this topic.
            Please format everything clearly with headings.
            """
            
            # Requesting content from Gemini
            response = model.generate_content(prompt)
            
            # Displaying the output (Requirement 1, 2, 3, 5)
            st.markdown("---")
            st.markdown(response.text)
            
            st.balloons() # Visual celebration for generating the plan
