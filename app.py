import random
from datetime import date

# AI PERSONAL WELLNESS MONITORING ASSISTANT

users = {}
records = []

print("=" * 50)
print(" AI PERSONAL WELLNESS MONITORING ASSISTANT ")
print("=" * 50)

# USER REGISTRATION

print("\n1. USER REGISTRATION")

username = input("Create username: ")
password = input("Create password: ")

users[username] = password

print("\nRegistration successful!")

# USER LOGIN

print("\n2. USER LOGIN")

login_user = input("Enter username: ")
login_pass = input("Enter password: ")

if login_user not in users or users[login_user] != login_pass:
    print("Invalid login!")
    exit()

print("\nLogin successful!")
print("Welcome", login_user)

# MACHINE LEARNING MODEL
# Simple nearest-centroid classifier

training_data = [
    [8, 8, 40, "Balanced habits"],
    [7, 7, 30, "Balanced habits"],
    [9, 8, 45, "Balanced habits"],
    [3, 4, 5, "Needs attention"],
    [2, 5, 0, "Needs attention"],
    [4, 6, 10, "Needs attention"]
]

def predict_wellness(water, sleep, exercise):

    classes = ["Balanced habits", "Needs attention"]
    centroids = {}

    for label in classes:
        rows = [r for r in training_data if r[3] == label]

        centroids[label] = [
            sum(r[i] for r in rows) / len(rows)
            for i in range(3)
        ]

    distances = {}

    for label in classes:
        center = centroids[label]

        distances[label] = (
            (water - center[0]) ** 2 +
            (sleep - center[1]) ** 2 +
            ((exercise - center[2]) / 10) ** 2
        )

    return min(distances, key=distances.get)

# DAILY WELLNESS TRACKING

print("\n3. DAILY WELLNESS TRACKING")

water = int(input("Enter water intake (glasses): "))
sleep = float(input("Enter sleep hours: "))
exercise = int(input("Enter exercise minutes: "))

print("\nSelect your mood:")
print("1. Happy")
print("2. Normal")
print("3. Stressed")
print("4. Tired")

mood_choice = input("Enter choice: ")

moods = {
    "1": "Happy",
    "2": "Normal",
    "3": "Stressed",
    "4": "Tired"
}

mood = moods.get(mood_choice, "Normal")

# MACHINE LEARNING PREDICTION

print("\n4. MACHINE LEARNING ANALYSIS")

result = predict_wellness(water, sleep, exercise)

print("ML Prediction:", result)

# RECOMMENDATION SYSTEM

print("\n5. PERSONALIZED RECOMMENDATIONS")

recommendations = []

if water < 6:
    recommendations.append("Drink water regularly.")

if sleep < 7:
    recommendations.append("Try to maintain a regular sleep schedule.")

if exercise < 20:
    recommendations.append("Consider taking a short daily walk.")

if mood == "Stressed":
    recommendations.append("Try relaxation or deep breathing.")

if mood == "Tired":
    recommendations.append("Take a suitable rest break.")

if not recommendations:
    recommendations.append("Continue maintaining your daily habits.")

for item in recommendations:
    print("-", item)

# GENERATIVE AI STYLE REPORT

print("\n6. AI GENERATED WELLNESS REPORT")

print("=" * 50)
print("       PERSONAL WELLNESS REPORT")
print("=" * 50)

print("User Name:", login_user)
print("Date:", date.today())

print("\nDAILY HABITS")
print("Water Intake:", water, "glasses")
print("Sleep:", sleep, "hours")
print("Exercise:", exercise, "minutes")
print("Mood:", mood)

print("\nMACHINE LEARNING RESULT")
print(result)

print("\nPERSONALIZED SUGGESTIONS")

for item in recommendations:
    print("-", item)

print("\nCONCLUSION")
print("This report summarizes your daily wellness habits.")
print("Maintain a balanced and healthy daily routine.")

print("\n" + "=" * 50)
print("       PROJECT COMPLETED SUCCESSFULLY")
print("=" * 50)

# SAVE SESSION RECORD

records.append({
    "Date": str(date.today()),
    "Water": water,
    "Sleep": sleep,
    "Exercise": exercise,
    "Mood": mood,
    "Result": result
})

print("\n7. WELLNESS RECORDS")

for record in records:
    print(record)

print("\nThank you for using AI Wellness Assistant!")
