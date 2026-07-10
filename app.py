import streamlit as st

st.set_page_config(
    page_title="AI Learning Buddy",
    page_icon="🤖",
    layout="centered"
)

# -------------------------------
# Title
# -------------------------------
st.title("🤖 AI Learning Buddy")
st.header("📘 Learn Binary Search")

st.markdown("""
### 📖 What is Binary Search?

Binary Search is a **fast searching algorithm** used to find an element in a **sorted array**.

Instead of checking every element one by one, Binary Search:

1. Finds the **middle element**.
2. Compares it with the target value.
3. If the target is smaller, it searches the **left half**.
4. If the target is larger, it searches the **right half**.
5. This process continues until the element is found or no elements remain.

### ✅ Condition
The array must be **sorted**.

### ⏱ Time Complexity
**O(log n)**

### 💾 Space Complexity
**O(1)**
""")

st.divider()

# -------------------------------
# Example
# -------------------------------
st.subheader("🎯 Interactive Example")

numbers = [5, 10, 15, 20, 25, 30, 35]

st.write("Sorted Array:")
st.code(numbers)

target = st.number_input(
    "Enter a number to search:",
    min_value=5,
    max_value=35,
    step=5
)

if st.button("🔍 Search"):

    low = 0
    high = len(numbers) - 1
    found = False
    steps = []

    while low <= high:

        mid = (low + high) // 2

        steps.append(
            f"Low = {low}, High = {high}, Mid = {mid}, Value = {numbers[mid]}"
        )

        if numbers[mid] == target:
            found = True
            break

        elif target < numbers[mid]:
            high = mid - 1

        else:
            low = mid + 1

    st.subheader("📌 Search Process")

    for step in steps:
        st.write(step)

    if found:
        st.success(f"✅ {target} found successfully!")

    else:
        st.error(f"❌ {target} not found.")

st.divider()

# -------------------------------
# Real Life Example
# -------------------------------
st.subheader("🌍 Real-Life Example")

if st.button("Show Real-Life Example"):

    st.info("""
📚 Imagine you are searching for the word **Python** in a dictionary.

Instead of reading every page:

➡️ Open the middle page.

➡️ If your word comes before that page, search the left half.

➡️ Otherwise search the right half.

➡️ Repeat the process until you find the word.

This is exactly how Binary Search works.
""")

st.divider()

# -------------------------------
# Quiz
# -------------------------------
st.subheader("📝 Quiz")

score = 0

q1 = st.radio(
    "1. Binary Search works on:",
    ["Sorted Array", "Unsorted Array", "Any Array"]
)

q2 = st.radio(
    "2. What is the Time Complexity of Binary Search?",
    ["O(n)", "O(log n)", "O(n²)"]
)

q3 = st.radio(
    "3. Which element is checked first?",
    ["First Element", "Middle Element", "Last Element"]
)

q4 = st.radio(
    "4. If the target is smaller than the middle element, Binary Search moves to:",
    ["Left Half", "Right Half", "Stops Searching"]
)

q5 = st.radio(
    "5. Binary Search is faster because:",
    [
        "It checks every element",
        "It divides the search space into half",
        "It sorts the array every time"
    ]
)

if st.button("Submit Quiz"):

    if q1 == "Sorted Array":
        score += 1

    if q2 == "O(log n)":
        score += 1

    if q3 == "Middle Element":
        score += 1

    if q4 == "Left Half":
        score += 1

    if q5 == "It divides the search space into half":
        score += 1

    st.subheader("🎯 Quiz Result")
    st.write(f"### Your Score: **{score}/5**")

    if score == 5:
        st.balloons()
        st.success("🎉 Excellent! You have mastered Binary Search.")

    elif score >= 3:
        st.info("👍 Good Job! Keep Practicing.")

    else:
        st.warning("📚 Read the explanation again and try once more.")

st.divider()

# -------------------------------
# Feedback
# -------------------------------
st.subheader("💬 Feedback")

rating = st.slider(
    "⭐ Rate this learning experience",
    1,
    5,
    5
)

feedback = st.text_area(
    "Write your feedback or suggestions:"
)

if st.button("Submit Feedback"):

    st.success("✅ Thank you for your feedback!")

    st.write(f"⭐ **Rating:** {rating}/5")

    if feedback.strip():
        st.write("📝 **Your Feedback:**")
        st.write(feedback)

    else:
        st.info("No written feedback provided.")

st.divider()

st.caption("Made with ❤️ using Streamlit")