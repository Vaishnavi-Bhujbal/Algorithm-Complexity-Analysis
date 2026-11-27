
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import time
import random

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Algorithm Complexity Analysis",
    page_icon="📊",
    layout="wide"
)

# ---------------- CUSTOM STYLE ----------------
st.markdown("""
<style>
.main {
    background-color: #0e1117;
}
[data-testid="stMetric"] {
    background-color: #1c2333;
    padding: 16px;
    border-radius: 12px;
}
.stButton button {
    border-radius: 8px;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

# ---------------- SESSION STATE ----------------
if "data" not in st.session_state:
    st.session_state.data = [45, 12, 78, 23, 9, 56, 34]

if "history" not in st.session_state:
    st.session_state.history = []

# ---------------- SIDEBAR ----------------
st.sidebar.title("📊 Algorithm Analyzer")
st.sidebar.caption("Algorithm Complexity Analysis System")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Dataset Manager",
        "Sorting Visualizer",
        "Searching Visualizer",
        "Algorithm Recommendation",
        "Performance Analyzer",
        "Experiment History",
        "Learn Big-O"
    ]
)

# ---------------- HELPER ----------------
def add_history(operation, algorithm, size, comparisons, elapsed):
    st.session_state.history.append({
        "Operation": operation,
        "Algorithm": algorithm,
        "Data Size": size,
        "Comparisons": comparisons,
        "Execution Time (ms)": round(elapsed * 1000, 4)
    })


# ==================================================
# DASHBOARD
# ==================================================
if page == "Dashboard":

    st.title("📊 Algorithm Complexity Analysis")
    st.write(
        "An interactive platform to analyze, compare and visualize "
        "the performance of different algorithms."
    )

    col1, col2, col3 = st.columns(3)

    col1.metric("Available Sorting Algorithms", "4")
    col2.metric("Available Searching Algorithms", "2")
    col3.metric("Current Dataset Size", len(st.session_state.data))

    st.subheader("Current Dataset")

    st.write(st.session_state.data)

    if st.session_state.data:
        fig = px.bar(
            x=list(range(len(st.session_state.data))),
            y=st.session_state.data,
            labels={"x": "Index", "y": "Value"},
            title="Dataset Visualization"
        )
        st.plotly_chart(fig, use_container_width=True)

    st.subheader("System Features")

    c1, c2 = st.columns(2)

    with c1:
        st.info("📁 Dataset Management\n\nEnter, generate or upload datasets.")

        st.info("🔄 Sorting Visualization\n\nCompare sorting algorithms.")

        st.info("🔍 Searching Visualization\n\nPerform linear and binary search.")

    with c2:
        st.info("💡 Algorithm Recommendation\n\nGet algorithm suggestions based on input.")

        st.info("📈 Performance Analysis\n\nStudy time complexity using graphs.")

        st.info("📚 Learn Big-O\n\nUnderstand algorithm complexity.")


# ==================================================
# DATASET MANAGER
# ==================================================
elif page == "Dataset Manager":

    st.title("📁 Dataset Manager")

    st.subheader("1. Enter Your Own Dataset")

    user_input = st.text_area(
        "Enter numbers separated by commas",
        placeholder="Example: 45, 12, 78, 23, 9"
    )

    if st.button("Load Manual Dataset"):
        try:
            values = [
                int(x.strip()) for x in user_input.split(",")
                if x.strip()
            ]

            if values:
                st.session_state.data = values
                st.success("Dataset loaded successfully!")
            else:
                st.warning("Please enter at least one number.")

        except ValueError:
            st.error("Please enter valid integer values separated by commas.")

    st.divider()

    st.subheader("2. Generate Dataset")

    size = st.slider("Select dataset size", 5, 1000, 20)

    dataset_type = st.selectbox(
        "Choose dataset type",
        ["Random", "Already Sorted", "Reverse Sorted", "Nearly Sorted"]
    )

    if st.button("Generate Dataset"):

        if dataset_type == "Random":
            values = random.sample(range(1, size * 10 + 1), size)

        elif dataset_type == "Already Sorted":
            values = list(range(1, size + 1))

        elif dataset_type == "Reverse Sorted":
            values = list(range(size, 0, -1))

        else:
            values = list(range(1, size + 1))
            for _ in range(max(1, size // 10)):
                i, j = random.sample(range(size), 2)
                values[i], values[j] = values[j], values[i]

        st.session_state.data = values
        st.success("Dataset generated successfully!")

    st.divider()

    st.subheader("3. Upload CSV Dataset")

    uploaded_file = st.file_uploader("Upload CSV file", type=["csv"])

    if uploaded_file is not None:

        try:
            df = pd.read_csv(uploaded_file)

            st.write("CSV Preview")
            st.dataframe(df.head())

            numeric_columns = df.select_dtypes(include=np.number).columns.tolist()

            if numeric_columns:

                selected_column = st.selectbox(
                    "Select numeric column",
                    numeric_columns
                )

                if st.button("Load CSV Dataset"):
                    values = df[selected_column].dropna().tolist()

                    if values:
                        st.session_state.data = values
                        st.success("CSV dataset loaded successfully!")
                    else:
                        st.warning("Selected column has no numeric values.")

            else:
                st.error("No numeric columns found in this CSV.")

        except Exception as e:
            st.error(f"Unable to read CSV: {e}")

    st.divider()

    st.subheader("Current Dataset")
    st.write(st.session_state.data)
    st.metric("Total Records", len(st.session_state.data))


# ==================================================
# SORTING VISUALIZER
# ==================================================
elif page == "Sorting Visualizer":

    st.title("🔄 Sorting Algorithm Visualizer")

    st.write("Select an algorithm and sort your current dataset.")

    algorithm = st.selectbox(
        "Select Sorting Algorithm",
        ["Bubble Sort", "Insertion Sort", "Merge Sort", "Quick Sort"]
    )

    st.subheader("Input Dataset")
    st.write(st.session_state.data)

    if st.button("Run Sorting Algorithm", type="primary"):

        arr = st.session_state.data.copy()
        comparisons = 0
        start_time = time.perf_counter()

        # ---------- BUBBLE SORT ----------
        if algorithm == "Bubble Sort":

            n = len(arr)

            for i in range(n):
                for j in range(0, n - i - 1):

                    comparisons += 1

                    if arr[j] > arr[j + 1]:
                        arr[j], arr[j + 1] = arr[j + 1], arr[j]

        # ---------- INSERTION SORT ----------
        elif algorithm == "Insertion Sort":

            for i in range(1, len(arr)):

                key = arr[i]
                j = i - 1

                while j >= 0:
                    comparisons += 1

                    if arr[j] > key:
                        arr[j + 1] = arr[j]
                        j -= 1
                    else:
                        break

                arr[j + 1] = key

        # ---------- MERGE SORT ----------
        elif algorithm == "Merge Sort":

            comparisons_count = [0]

            def merge_sort(a):

                if len(a) <= 1:
                    return a

                mid = len(a) // 2
                left = merge_sort(a[:mid])
                right = merge_sort(a[mid:])

                result = []
                i = j = 0

                while i < len(left) and j < len(right):

                    comparisons_count[0] += 1

                    if left[i] <= right[j]:
                        result.append(left[i])
                        i += 1
                    else:
                        result.append(right[j])
                        j += 1

                return result + left[i:] + right[j:]

            arr = merge_sort(arr)
            comparisons = comparisons_count[0]

        # ---------- QUICK SORT ----------
        elif algorithm == "Quick Sort":

            comparisons_count = [0]

            def quick_sort(a):

                if len(a) <= 1:
                    return a

                pivot = a[-1]
                left = []
                right = []

                for x in a[:-1]:

                    comparisons_count[0] += 1

                    if x <= pivot:
                        left.append(x)
                    else:
                        right.append(x)

                return quick_sort(left) + [pivot] + quick_sort(right)

            arr = quick_sort(arr)
            comparisons = comparisons_count[0]

        elapsed = time.perf_counter() - start_time

        st.success("Sorting completed successfully!")

        st.subheader("Sorted Output")
        st.write(arr)

        col1, col2, col3 = st.columns(3)

        col1.metric("Algorithm", algorithm)
        col2.metric("Comparisons", comparisons)
        col3.metric("Execution Time", f"{elapsed * 1000:.4f} ms")

        st.subheader("Sorted Dataset Visualization")

        fig = px.bar(
            x=list(range(len(arr))),
            y=arr,
            labels={"x": "Index", "y": "Value"},
            title=f"{algorithm} Result"
        )

        st.plotly_chart(fig, use_container_width=True)

        add_history(
            "Sorting",
            algorithm,
            len(arr),
            comparisons,
            elapsed
        )


# ==================================================
# SEARCHING VISUALIZER
# ==================================================
elif page == "Searching Visualizer":

    st.title("🔍 Searching Algorithm Visualizer")

    algorithm = st.selectbox(
        "Select Searching Algorithm",
        ["Linear Search", "Binary Search"]
    )

    st.write("Current Dataset")
    st.write(st.session_state.data)

    target = st.number_input(
        "Enter the number to search",
        value=st.session_state.data[0] if st.session_state.data else 0,
        step=1
    )

    if st.button("Search", type="primary"):

        arr = st.session_state.data.copy()
        comparisons = 0
        position = -1

        start_time = time.perf_counter()

        if algorithm == "Linear Search":

            for i, value in enumerate(arr):

                comparisons += 1

                if value == target:
                    position = i
                    break

        else:

            arr.sort()

            low = 0
            high = len(arr) - 1

            while low <= high:

                mid = (low + high) // 2
                comparisons += 1

                if arr[mid] == target:
                    position = mid
                    break

                elif arr[mid] < target:
                    low = mid + 1

                else:
                    high = mid - 1

        elapsed = time.perf_counter() - start_time

        if position != -1:
            st.success(f"Element found at index {position}.")
        else:
            st.error("Element not found in the dataset.")

        c1, c2, c3 = st.columns(3)

        c1.metric("Algorithm", algorithm)
        c2.metric("Comparisons", comparisons)
        c3.metric("Execution Time", f"{elapsed * 1000:.4f} ms")

        if algorithm == "Binary Search":
            st.info("Binary Search works on sorted data. The displayed index belongs to the sorted dataset.")

        add_history(
            "Searching",
            algorithm,
            len(arr),
            comparisons,
            elapsed
        )


# ==================================================
# ALGORITHM RECOMMENDATION
# ==================================================
elif page == "Algorithm Recommendation":

    st.title("💡 Algorithm Recommendation System")

    st.write(
        "Provide your input requirements to get a suitable algorithm recommendation."
    )

    operation = st.selectbox(
        "Select Operation",
        ["Sorting", "Searching"]
    )

    data_size = st.number_input(
        "Enter Dataset Size",
        min_value=1,
        max_value=1000000,
        value=10000
    )

    already_sorted = st.radio(
        "Is the dataset already sorted?",
        ["Yes", "No"]
    )

    priority = st.selectbox(
        "Select Your Priority",
        ["Speed", "Memory", "Simplicity"]
    )

    if st.button("Recommend Algorithm", type="primary"):

        if operation == "Sorting":

            if data_size <= 20:
                recommended = "Insertion Sort"
                reason = "Suitable for small datasets because it is simple and has low overhead."

            elif priority == "Memory":
                recommended = "Quick Sort (in-place implementation)"
                reason = "It generally uses less auxiliary memory than Merge Sort, although recursion requires stack space."

            elif priority == "Simplicity":
                recommended = "Merge Sort"
                reason = "It provides predictable O(n log n) time complexity and is easy to explain."

            else:
                recommended = "Quick Sort"
                reason = "It often performs well in practice, with average O(n log n) time complexity."

        else:

            if already_sorted == "Yes":
                recommended = "Binary Search"
                reason = "It searches sorted data in O(log n) time."

            elif priority == "Speed":
                recommended = "Binary Search after sorting"
                reason = "Sorting first can make repeated searches faster, but sorting has an additional cost."

            else:
                recommended = "Linear Search"
                reason = "It can search unsorted data directly without requiring sorting."

        st.success(f"Recommended Algorithm: {recommended}")
        st.write(f"**Reason:** {reason}")

        st.subheader("Recommendation Details")

        if "Binary Search" in recommended:
            st.write("Time Complexity: O(log n) for searching sorted data.")

        elif recommended == "Insertion Sort":
            st.write("Best Case: O(n), Average and Worst Case: O(n²).")

        elif recommended == "Merge Sort":
            st.write("Time Complexity: O(n log n). Auxiliary Space: O(n).")

        elif recommended.startswith("Quick Sort"):
            st.write("Average Time Complexity: O(n log n). Worst Case: O(n²).")

        else:
            st.write("Time Complexity: O(n).")


# ==================================================
# PERFORMANCE ANALYZER
# ==================================================
elif page == "Performance Analyzer":

    st.title("📈 Performance Analyzer")

    st.write(
        "Compare theoretical time complexity growth for different algorithms."
    )

    n_values = np.arange(1, 101)

    complexity_data = pd.DataFrame({
        "Input Size": n_values,
        "O(1)": np.ones(100),
        "O(log n)": np.log2(n_values),
        "O(n)": n_values,
        "O(n log n)": n_values * np.log2(n_values),
        "O(n²)": n_values ** 2
    })

    selected_complexities = st.multiselect(
        "Select Complexity Curves",
        ["O(1)", "O(log n)", "O(n)", "O(n log n)", "O(n²)"],
        default=["O(log n)", "O(n)", "O(n log n)", "O(n²)"]
    )

    if selected_complexities:

        plot_data = complexity_data[
            ["Input Size"] + selected_complexities
        ]

        fig = px.line(
            plot_data,
            x="Input Size",
            y=selected_complexities,
            title="Theoretical Time Complexity Comparison"
        )

        st.plotly_chart(fig, use_container_width=True)

    else:
        st.warning("Select at least one complexity curve.")

    st.info(
        "Note: This graph shows theoretical growth rates, not actual measured execution times."
    )


# ==================================================
# EXPERIMENT HISTORY
# ==================================================
elif page == "Experiment History":

    st.title("📜 Experiment History")

    if st.session_state.history:

        df = pd.DataFrame(st.session_state.history)

        st.dataframe(df, use_container_width=True)

        st.subheader("Comparison of Algorithm Execution Times")

        fig = px.bar(
            df,
            x="Algorithm",
            y="Execution Time (ms)",
            color="Operation",
            title="Execution Time Comparison"
        )

        st.plotly_chart(fig, use_container_width=True)

        csv = df.to_csv(index=False).encode("utf-8")

        st.download_button(
            "Download Experiment History",
            data=csv,
            file_name="algorithm_experiment_history.csv",
            mime="text/csv"
        )

        if st.button("Clear Experiment History"):
            st.session_state.history = []
            st.rerun()

    else:
        st.info("No experiments performed yet. Run an algorithm to create history.")


# ==================================================
# LEARN BIG O
# ==================================================
elif page == "Learn Big-O":

    st.title("📚 Learn Big-O Notation")

    st.write(
        "Big-O notation describes how an algorithm's resource usage grows "
        "as the input size increases."
    )

    st.subheader("Common Time Complexities")

    explanations = {
        "O(1) - Constant Time":
            "The execution time remains approximately constant regardless of input size. Example: accessing an array element by index.",

        "O(log n) - Logarithmic Time":
            "The problem size is reduced in each step. Example: Binary Search.",

        "O(n) - Linear Time":
            "The work grows in proportion to the input size. Example: Linear Search.",

        "O(n log n) - Linearithmic Time":
            "Common in efficient sorting algorithms. Example: Merge Sort and average-case Quick Sort.",

        "O(n²) - Quadratic Time":
            "The work can grow with the square of the input size. Example: Bubble Sort and Insertion Sort in the worst case."
    }

    for heading, description in explanations.items():
        with st.expander(heading):
            st.write(description)

    st.subheader("Complexity Growth Graph")

    n = np.arange(1, 51)

    df = pd.DataFrame({
        "Input Size": n,
        "O(1)": np.ones(len(n)),
        "O(log n)": np.log2(n),
        "O(n)": n,
        "O(n log n)": n * np.log2(n),
        "O(n²)": n ** 2
    })

    fig = px.line(
        df,
        x="Input Size",
        y=["O(1)", "O(log n)", "O(n)", "O(n log n)", "O(n²)"],
        title="Big-O Complexity Growth"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.caption(
        "A lower growth rate generally indicates better scalability as input size increases."
    )


# ---------------- FOOTER ----------------
st.sidebar.divider()
st.sidebar.caption("Algorithm Complexity Analysis System")
st.sidebar.caption("Developed using Python and Streamlit")
