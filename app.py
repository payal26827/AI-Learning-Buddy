import streamlit as st

st.set_page_config(page_title="AI Learning Buddy", page_icon="🤖")

st.title("🤖 AI Learning Buddy")
st.subheader("Topic: Binary Search")

st.write("""
Welcome! This AI Learning Buddy helps beginners understand Binary Search.
""")

# Topic Explanation
st.header("📘 What is Binary Search?")
st.write("""
Binary Search is a searching algorithm used to find an element in a sorted array.
It compares the target element with the middle element and repeatedly divides the search space into half.
Time Complexity: O(log n)
""")

# Real-life Example
st.header("📖 Real-Life Example")
if st.button("Show Example"):
    st.success(
        "Imagine searching for a word in a dictionary. "
        "You open the middle page first and then move left or right until you find the word."
    )

# Quiz
st.header("📝 Quiz")

q1 = st.radio(
    "1. Binary Search works on:",
    ["Sorted Array", "Unsorted Array", "Any Array"]
)

q2 = st.radio(
    "2. Time Complexity of Binary Search:",
    ["O(n)", "O(log n)", "O(n²)"]
)

if st.button("Submit Quiz"):
    score = 0

    if q1 == "Sorted Array":
        score += 1

    if q2 == "O(log n)":
        score += 1

    st.success(f"Your Score: {score}/2")

    if score == 2:
        st.balloons()
        st.write("Excellent! You understand the basics of Binary Search.")
    else:
        st.warning("Keep practicing! Review the explanation and try again.")

# Feedback
st.header("💬 Feedback")

name = st.text_input("Enter your name")

if name:
    st.info(f"Great work, {name}! Keep practicing Binary Search to strengthen your DSA skills.")