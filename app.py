import streamlit as st

# Set web page metadata
st.set_page_config(page_title="Calisthenics Routine Generator", page_icon="🏋️")

# 1. Progression Database
EXERCISE_DATABASE = {
    "Push": {
        1: "Incline Wall/Bench Push-ups",
        2: "Kneeling Push-ups",
        3: "Standard Bodyweight Push-ups",
        4: "Advanced Dips / Diamond Push-ups"
    },
    "Pull": {
        1: "Doorframe Bodyweight Rows",
        2: "Australian Horizontal Bar Rows",
        3: "Scapula Pull-ups / Negative Pull-ups",
        4: "Strict Pull-ups / Chin-ups"
    },
    "Legs": {
        1: "Assisted Chair Squats",
        2: "Standard Bodyweight Air Squats",
        3: "Walking Lunges / Bulgarian Split Squats",
        4: "Pistol Squats (Single Leg)"
    },
    "Core": {
        1: "Dead Bug / Standard Plank",
        2: "Knee Raises / Lying Leg Raises",
        3: "Tucked Hollow Body Hold",
        4: "Hanging Leg Raises / Full Hollow Hold"
    }
}

# 2. Logic Controller
def determine_difficulty_tier(gender: str, weight_kg: float) -> int:
    gender = gender.lower()
    if gender == "male":
        if weight_kg < 65: return 3
        elif weight_kg <= 85: return 2
        else: return 1
    elif gender == "female":
        if weight_kg < 55: return 3
        elif weight_kg <= 70: return 2
        else: return 1
    return 2

# 3. Web UI Elements
st.title("🏋️ Calisthenics Routine Generator")
st.write("Get a custom bodyweight workout plan calculated instantly from your body metrics.")

# User inputs via sidebar or main layout
col1, col2 = st.columns(2)
with col1:
    gender = st.selectbox("Select Gender", ["Male", "Female", "Other"])
with col2:
    weight = st.number_input("Enter Body Weight (kg)", min_value=30.0, max_value=200.0, value=70.0, step=0.5)

if st.button("Generate My Custom Routine", type="primary"):
    tier = determine_difficulty_tier(gender, weight)
    
    st.success(f"### Profile Analysis: Assigned Progression Tier {tier} / 4")
    st.info("💡 **Execution Tip:** Maintain strict form. If your lower back arches, drop down a tier.")
    
    # Calculate set and rep ranges based on weight metrics
    if weight > 90:
        sets, reps = 3, "6-8 reps"
    elif weight < 60:
        sets, reps = 4, "10-12 reps"
    else:
        sets, reps = 3, "8-10 reps"
        
    # Render Output Layout
    st.write("### 📋 Your Step-by-Step Training Plan:")
    for movement, tiers in EXERCISE_DATABASE.items():
        with st.container():
            st.markdown(f"#### **{movement} Focus:** {tiers[tier]}")
            st.caption(f"🎯 Target Volume: **{sets} Sets x {reps}** | ⏱️ Rest: 90 seconds between sets")
            st.divider()
