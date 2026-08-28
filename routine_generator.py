import sys

# 1. Database of Calisthenics Progressions scaled by Tier (1 = Easiest, 4 = Hardest)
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

def determine_difficulty_tier(gender: str, weight_kg: float) -> int:
    """
    Calculates the ideal exercise progression tier (1-4) 
    based on Relative Strength Ratios derived from weight and gender.
    """
    gender = gender.strip().lower()
    
    # Establish baseline tier based on weight distribution categories
    if gender == "male":
        if weight_kg < 65:
            tier = 3  # Lighter: High relative strength advantage
        elif weight_kg <= 85:
            tier = 2  # Average weight profile
        else:
            tier = 1  # Heavy: High joint load, must start safe
            
    elif gender == "female":
        if weight_kg < 55:
            tier = 3
        elif weight_kg <= 70:
            tier = 2
        else:
            tier = 1
    else:
        # Default fallback logic for edge-cases
        tier = 2 if weight_kg <= 75 else 1

    return tier

def generate_calisthenics_routine(gender: str, weight_kg: float):
    """Generates and prints the fully structured step-by-step workout routine."""
    print("=" * 60)
    print(f"   CALISTHENICS ROUTINE GENERATOR — PROFILE ANALYSIS")
    print("=" * 60)
    print(f" Target Profile: {gender.upper()} | Weight: {weight_kg} kg")
    
    # Calculate target tier
    target_tier = determine_difficulty_tier(gender, weight_kg)
    print(f" Assigned Training Level: Progression Tier {target_tier}/4")
    print("-" * 60)
    print("YOUR STEP-BY-STEP WORKOUT PLAN:")
    print("-" * 60)
    
    step = 1
    # Loop through the core movements patterns to assemble the routine
    for movement_pattern, tiers in EXERCISE_DATABASE. ...:
        exercise_name = tiers[target_tier]
        
        # Adjust targets based on volume limitations of higher mass
        if weight_kg > 90:
            sets, reps = 3, "6-8 reps"
        elif weight_kg < 60:
            sets, reps = 4, "10-12 reps"
        else:
            sets, reps = 3, "8-10 reps"
            
        print(f"Step {step}. [{movement_pattern}] {exercise_name}")
        print(f"        👉 Target: {sets} Sets x {reps} (Rest: 90 seconds between sets)")
        step += 1
        
    print("=" * 60)
    print("💡 Execution Tip: Maintain strict form. If your lower back arches")
    print("   or tempo drops, drop down one tier to prevent injury.")
    print("=" * 60)

# 2. Program Execution Interface
if __name__ == "__main__":
    print("Enter Profile Data Details:")
    user_gender = input("Gender (Male/Female): ")
    try:
        user_weight = float(input("Body Weight (in kg): "))
        generate_calisthenics_routine(user_gender, user_weight)
    except ValueError:
        print("❌ Error: Please enter a valid number for weight.")
