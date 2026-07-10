import streamlit as st

st.set_page_config(
    page_title="AI Learning Buddy",
    page_icon="🤖",
    layout="wide"
)

# ===============================
# TITLE
# ===============================

st.title("🤖 AI Learning Buddy")
st.subheader("Learn Binary Search in a Simple Way")

st.markdown("---")

# ===============================
# TOPIC
# ===============================

st.header("📚 Topic Selected")

st.success("Binary Search")

st.write("""
Binary Search is one of the fastest searching algorithms.
It is used to search an element in a **sorted array**.
Instead of checking every element one by one,
it repeatedly checks the middle element and reduces
the search space into half.
""")

st.markdown("---")

# ===============================
# AI PERSONA
# ===============================

st.header("👨‍🏫 AI Buddy Persona")

st.info("""
Name: BuddyBot

Role:
I am a friendly AI tutor who teaches beginners in simple language.
I explain concepts step by step, give real-life examples,
ask quiz questions, encourage learners, and provide helpful feedback.
I always use simple English and motivate students to keep learning.
""")

with st.expander("📜 Persona Prompt"):

    st.code("""
You are BuddyBot, a friendly AI tutor.

Teach beginners in simple language.

Explain one concept at a time.

Give real-life examples.

Ask quiz questions.

Provide encouraging feedback.

Be patient and supportive.

Never use difficult words unless you explain them.
""")

st.markdown("---")

# ===============================
# PROMPT TEMPLATES
# ===============================

st.header("📝 Reusable Prompt Templates")

st.write("These prompt templates can be used for any topic.")

with st.expander("1️⃣ Explain a Topic"):

    st.code("""
Explain the topic {Topic} in very simple language for beginners.
Use step-by-step explanation.
""")

with st.expander("2️⃣ Real-life Example"):

    st.code("""
Give one simple real-life example to explain {Topic}.
""")

with st.expander("3️⃣ Generate Quiz"):

    st.code("""
Generate 5 multiple-choice questions about {Topic}
with correct answers.
""")

with st.expander("4️⃣ Evaluate Learner Answer"):

    st.code("""
Evaluate the learner's answer.
Tell whether it is correct or incorrect.
Explain the correct answer simply.
""")

with st.expander("5️⃣ Full Learning Session"):

    st.code("""
Teach {Topic} step by step.

Explain the concept.

Give one real-life example.

Ask five quiz questions.

Check answers.

Give feedback.

Encourage the learner to continue learning.
""")

st.markdown("---")

# ===============================
# TOPIC EXPLANATION
# ===============================

st.header("📖 Learn Binary Search")

st.markdown("""
### What is Binary Search?

Binary Search is a searching algorithm used to find
an element inside a sorted list.

Instead of checking every number,
it checks the middle element first.

If the required number is smaller,
it searches the left half.

If the required number is larger,
it searches the right half.

This process continues until the element is found.

### Conditions

✅ Array must be sorted.

### Time Complexity

O(log n)

### Space Complexity

O(1)
""")

st.info("💡 Binary Search is much faster than Linear Search for large sorted arrays.")

st.markdown("---")
# ===============================
# INTERACTIVE DEMO
# ===============================

st.header("🎯 Interactive Binary Search Demo")

numbers = [5, 10, 15, 20, 25, 30, 35]

st.write("### Sorted Array")
st.code(numbers)

target = st.number_input(
    "Enter a number to search",
    min_value=5,
    max_value=35,
    step=5
)

if st.button("🔍 Start Binary Search"):

    low = 0
    high = len(numbers) - 1
    found = False

    st.subheader("Search Process")

    while low <= high:

        mid = (low + high) // 2

        st.write(
            f"Low = {low} | High = {high} | Mid = {mid} | Value = {numbers[mid]}"
        )

        if numbers[mid] == target:
            found = True
            st.success(f"✅ Element {target} found at index {mid}")
            break

        elif target < numbers[mid]:
            st.info(f"{target} is smaller than {numbers[mid]}. Searching Left Half.")
            high = mid - 1

        else:
            st.info(f"{target} is greater than {numbers[mid]}. Searching Right Half.")
            low = mid + 1

    if not found:
        st.error("Element not found.")

st.markdown("---")

# ===============================
# REAL LIFE EXAMPLE
# ===============================

st.header("🌍 Real-Life Example")

if st.button("Show Example"):

    st.success("""
Imagine you are searching for a word in a dictionary.

📖 Instead of reading every page,

➡ Open the middle page.

➡ If your word comes before it,
search the left half.

➡ Otherwise,
search the right half.

Repeat the same process until you find the word.

This is exactly how Binary Search works.
""")

st.markdown("---")

# ===============================
# SAMPLE LEARNING CONVERSATION
# ===============================

st.header("💬 Sample Learning Conversation")

with st.expander("View Conversation"):

    st.markdown("""
**Student:** What is Binary Search?

**AI Buddy:** Binary Search is a fast searching algorithm used on sorted arrays.

---

**Student:** Why should the array be sorted?

**AI Buddy:** Because Binary Search decides whether to search left or right based on the middle element. If the array is not sorted, this decision becomes incorrect.

---

**Student:** Can you give a real-life example?

**AI Buddy:** Yes! Searching for a word in a dictionary is a perfect example.

---

**Student:** Is Binary Search faster than Linear Search?

**AI Buddy:** Yes. Binary Search works in **O(log n)** time, while Linear Search takes **O(n)** time.
""")

st.markdown("---")

# ===============================
# KEY TAKEAWAYS
# ===============================

st.header("📌 Key Takeaways")

st.success("""
✔ Binary Search works only on sorted arrays.

✔ It checks the middle element first.

✔ It repeatedly divides the search space into two halves.

✔ Time Complexity = O(log n)

✔ Space Complexity = O(1)

✔ It is much faster than Linear Search for large datasets.
""")

st.markdown("---")

# ===============================
# RESPONSIBLE AI
# ===============================

st.header("🛡 Responsible AI")

st.warning("""
This AI Learning Buddy is designed to help beginners learn.

It may sometimes provide incomplete or incorrect information.

Always verify important concepts from trusted textbooks,
teachers, or official learning resources.

AI should support learning, not replace critical thinking.
""")

st.markdown("---")
# ===============================
# QUIZ
# ===============================

st.header("📝 Binary Search Quiz")

score = 0

q1 = st.radio(
    "1. Binary Search works on:",
    ["Sorted Array", "Unsorted Array", "Any Array"],
    key="q1"
)

q2 = st.radio(
    "2. What is the time complexity of Binary Search?",
    ["O(n)", "O(log n)", "O(n²)"],
    key="q2"
)

q3 = st.radio(
    "3. Which element is checked first in Binary Search?",
    ["First Element", "Middle Element", "Last Element"],
    key="q3"
)

q4 = st.radio(
    "4. If the target is greater than the middle element, where will Binary Search continue?",
    ["Left Half", "Right Half", "Stop Searching"],
    key="q4"
)

q5 = st.radio(
    "5. Which searching algorithm is generally faster for large sorted arrays?",
    ["Linear Search", "Binary Search", "Bubble Sort"],
    key="q5"
)

if st.button("Submit Quiz"):

    if q1 == "Sorted Array":
        score += 1

    if q2 == "O(log n)":
        score += 1

    if q3 == "Middle Element":
        score += 1

    if q4 == "Right Half":
        score += 1

    if q5 == "Binary Search":
        score += 1

    st.subheader("🎯 Quiz Result")
    st.write(f"### Your Score: {score}/5")

    if score == 5:
        st.balloons()
        st.success("🌟 Excellent! You have mastered Binary Search.")

    elif score >= 3:
        st.info("👍 Good Job! You have a good understanding of Binary Search.")

    else:
        st.warning("📖 Please review the explanation and try the quiz again.")

    st.markdown("### ✅ Correct Answers")

    st.write("1. Sorted Array")
    st.write("2. O(log n)")
    st.write("3. Middle Element")
    st.write("4. Right Half")
    st.write("5. Binary Search")

st.markdown("---")

# ===============================
# FEEDBACK
# ===============================

st.header("💬 Feedback")

rating = st.slider(
    "⭐ Rate this AI Learning Buddy",
    1,
    5,
    5
)

feedback = st.text_area(
    "Write your feedback or suggestions:"
)

if st.button("Submit Feedback"):

    st.success("✅ Thank you for your valuable feedback!")

    st.write(f"⭐ Rating: {rating}/5")

    if feedback.strip():
        st.write("📝 Your Feedback:")
        st.write(feedback)
    else:
        st.info("No written feedback provided.")

st.markdown("---")

# ===============================
# FOOTER
# ===============================

st.markdown(
    """
    ---
    ### 🎓 Project Information

    **Project:** AI Learning Buddy

    **Topic:** Binary Search

    **Developed Using:** Python + Streamlit

    **Features:**
    - 📘 Simple Explanation
    - 🌍 Real-life Example
    - 🎯 Interactive Binary Search Demo
    - 💬 Sample Learning Conversation
    - 📝 5-Question Quiz
    - ✅ Instant Feedback
    - 🛡 Responsible AI Tips
    - ⭐ User Feedback

    ❤️ Thank you for using AI Learning Buddy!
    """
)