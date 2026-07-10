import streamlit as st

st.set_page_config(page_title="AI Learning Buddy", page_icon="🤖", layout="centered")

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

**Condition:** The array must be **sorted**.

**Time Complexity:** `O(log n)`

**Space Complexity:** `O(1)`
""")

st.divider()

st.subheader("🎯 Example")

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
    steps = []

    found = False

    while low <= high:
        mid = (low + high) // 2
        steps.append(
            f"Low = {low}, High = {high}, Mid = {mid}, Middle Value = {numbers[mid]}"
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

st.subheader("🌍 Real-Life Example")

if st.button("Show Example"):
    st.info("""
📚 Imagine you are searching for the word **'Python'** in a dictionary.

You don't start from the first page.
Instead:
- Open the middle page.
- If your word comes before it, search the left half.
- Otherwise search the right half.
- Repeat until you find the word.

This is exactly how Binary Search works.
""")

st.divider()

st.subheader("📝 Quiz")

q1 = st.radio(
    "1. Binary Search works on:",
    ["Sorted Array", "Unsorted Array", "Any Array"]
)

q2 = st.radio(
    "2. What is the Time Complexity of Binary Search?",
    ["O(n)", "O(log n)", "O(n²)"]
)

if st.button("Submit Quiz"):
    score = 0

    if q1 == "Sorted Array":
        score += 1

    if q2 == "O(log n)":
        score += 1

    st.write(f"### 🎉 Your Score: {score}/2")

    if score == 2:
        st.balloons()
        st.success("Excellent! You understand Binary Search.")
    elif score == 1:
        st.warning("Good! Keep practicing.")
    else:
        st.error("Don't worry. Review the explanation and try again.")