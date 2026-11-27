
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import time

st.set_page_config(
    page_title="AlgoAnalyzer",
    page_icon="⚡",
    layout="wide"
)

# ---------------- CUSTOM DESIGN ----------------

st.markdown("""
<style>
.stApp {
    background-color: #101522;
    color: white;
}
[data-testid="stSidebar"] {
    background-color: #192235;
}
h1, h2, h3 {
    color: #65D6CE;
}
div[data-testid="stMetric"] {
    background: #202D42;
    padding: 18px;
    border-radius: 12px;
}
.stButton>button {
    background-color: #247D87;
    color: white;
    border-radius: 8px;
    border: none;
}
</style>
""", unsafe_allow_html=True)

# ---------------- SESSION STATE ----------------

if "data" not in st.session_state:
    st.session_state.data = [45, 12, 78, 23, 9, 56, 34]

if "history" not in st.session_state:
    st.session_state.history = []

# ---------------- SIDEBAR ----------------

st.sidebar.title("⚡ AlgoAnalyzer")
st.sidebar.caption("Algorithm Analysis Platform")

page = st.sidebar.radio(
    "MAIN MENU",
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

st.sidebar.divider()
st.sidebar.write("M.E. Computer Engineering Project")

# ---------------- DASHBOARD ----------------

if page == "Dashboard":

    st.title("⚡ Algorithm Complexity Analysis System")
    st.write("Analyze, visualize and compare algorithms interactively.")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Sorting Algorithms", "4")
    c2.metric("Searching Algorithms", "2")
    c3.metric("Dataset Records", len(st.session_state.data))
    c4.metric("Experiments", len(st.session_state.history))

    st.divider()

    st.subheader("Current Dataset")

    df = pd.DataFrame({"Values": st.session_state.data})
    st.dataframe(df, use_container_width=True)

    fig = px.bar(
        df,
        y="Values",
        title="Dataset Visualization"
    )
    st.plotly_chart(fig, use_container_width=True)

    st.info("Choose a module from the left sidebar to begin.")

# ---------------- DATASET MANAGER ----------------

elif page == "Dataset Manager":

    st.title("📁 Dataset Manager")

    tab1, tab2, tab3 = st.tabs([
        "Manual Input",
        "Generate Data",
        "Upload CSV"
    ])

    with tab1:
        numbers = st.text_area(
            "Enter numbers separated by commas",
            "45,12,78,23,9,56,34"
        )

        if st.button("Load Dataset"):
            try:
                values = [int(x.strip()) for x in numbers.split(",") if x.strip()]
                if not values:
                    st.warning("Enter at least one number.")
                else:
                    st.session_state.data = values
                    st.success("Dataset loaded successfully!")
            except ValueError:
                st.error("Please enter valid integers.")

    with tab2:
        size = st.slider("Dataset Size", 5, 1000, 50)
        style = st.selectbox(
            "Dataset Type",
            ["Random", "Sorted", "Reverse Sorted", "Nearly Sorted"]
        )

        if st.button("Generate Dataset"):
            values = np.random.randint(1, 1000, size).tolist()

            if style == "Sorted":
                values.sort()
            elif style == "Reverse Sorted":
                values.sort(reverse=True)
            elif style == "Nearly Sorted":
                values.sort()
                for _ in range(max(1, size // 20)):
                    a, b = np.random.randint(0, size, 2)
                    values[a], values[b] = values[b], values[a]

            st.session_state.data = values
            st.success("New dataset generated!")

    with tab3:
        file = st.file_uploader("Upload CSV", type=["csv"])

        if file:
            df = pd.read_csv(file)
            numeric_columns = df.select_dtypes(include="number").columns.tolist()

            if numeric_columns:
                column = st.selectbox("Choose numeric column", numeric_columns)
                if st.button("Import Selected Column"):
                    st.session_state.data = df[column].dropna().tolist()
                    st.success("CSV data imported!")
            else:
                st.warning("No numeric columns found.")

    st.write("Current dataset:", len(st.session_state.data), "records")
    st.dataframe(pd.DataFrame({"Values": st.session_state.data}))

# ---------------- SORTING VISUALIZER ----------------

elif page == "Sorting Visualizer":

    st.title("🔃 Sorting Algorithm Visualizer")

    algorithm = st.selectbox(
        "Choose Sorting Algorithm",
        ["Bubble Sort", "Insertion Sort", "Merge Sort", "Quick Sort"]
    )

    st.write("Input Dataset")
    st.write(st.session_state.data)

    if st.button("Run Sorting Algorithm"):

        arr = st.session_state.data.copy()
        comparisons = 0
        start = time.perf_counter()

        if algorithm == "Bubble Sort":
            n = len(arr)
            for i in range(n):
                for j in range(n-i-1):
                    comparisons += 1
                    if arr[j] > arr[j+1]:
                        arr[j], arr[j+1] = arr[j+1], arr[j]

        elif algorithm == "Insertion Sort":
            for i in range(1, len(arr)):
                key = arr[i]
                j = i - 1
                while j >= 0:
                    comparisons += 1
                    if arr[j] > key:
                        arr[j+1] = arr[j]
                        j -= 1
                    else:
                        break
                arr[j+1] = key

        elif algorithm == "Merge Sort":
            def merge_sort(a):
                nonlocal comparisons
                if len(a) <= 1:
                    return a
                mid = len(a) // 2
                left = merge_sort(a[:mid])
                right = merge_sort(a[mid:])
                result = []
                i = j = 0
                while i < len(left) and j < len(right):
                    comparisons += 1
                    if left[i] <= right[j]:
                        result.append(left[i])
                        i += 1
                    else:
                        result.append(right[j])
                        j += 1
                return result + left[i:] + right[j:]

            arr = merge_sort(arr)

        elif algorithm == "Quick Sort":
            def quick_sort(a):
                nonlocal comparisons
                if len(a) <= 1:
                    return a
                pivot = a[-1]
                left, right = [], []
                for x in a[:-1]:
                    comparisons += 1
                    if x <= pivot:
                        left.append(x)
                    else:
                        right.append(x)
                return quick_sort(left) + [pivot] + quick_sort(right)

            arr = quick_sort(arr)

        elapsed = (time.perf_counter() - start) * 1000

        st.subheader("Sorted Output")
        st.write(arr)

        c1, c2 = st.columns(2)
        c1.metric("Comparisons", comparisons)
        c2.metric("Execution Time", f"{elapsed:.4f} ms")

        fig = px.bar(y=arr, title="Sorted Dataset")
        st.plotly_chart(fig, use_container_width=True)

        st.session_state.history.append({
            "Operation": algorithm,
            "Records": len(arr),
            "Comparisons": comparisons,
            "Time (ms)": elapsed
        })

# ---------------- SEARCHING VISUALIZER ----------------

elif page == "Searching Visualizer":

    st.title("🔍 Searching Algorithm Visualizer")

    algorithm = st.selectbox(
        "Choose Searching Algorithm",
        ["Linear Search", "Binary Search"]
    )

    target = st.number_input("Enter target value", value=23)

    if st.button("Search"):

        arr = st.session_state.data.copy()
        comparisons = 0
        position = -1
        start = time.perf_counter()

        if algorithm == "Linear Search":
            for i, value in enumerate(arr):
                comparisons += 1
                if value == target:
                    position = i
                    break
        else:
            arr.sort()
            low, high = 0, len(arr)-1

            while low <= high:
                mid = (low+high)//2
                comparisons += 1

                if arr[mid] == target:
                    position = mid
                    break
                elif arr[mid] < target:
                    low = mid+1
                else:
                    high = mid-1

        elapsed = (time.perf_counter()-start)*1000

        if position >= 0:
            st.success(f"Target found at position {position} in the searched list.")
        else:
            st.error("Target not found.")

        st.metric("Comparisons", comparisons)
        st.metric("Execution Time", f"{elapsed:.4f} ms")

        st.session_state.history.append({
            "Operation": algorithm,
            "Records": len(arr),
            "Comparisons": comparisons,
            "Time (ms)": elapsed
        })

# ---------------- RECOMMENDATION ----------------

elif page == "Algorithm Recommendation":

    st.title("💡 Algorithm Recommendation System")

    operation = st.selectbox(
        "Select Operation",
        ["Sorting", "Searching"]
    )

    size = st.number_input(
        "Enter dataset size",
        min_value=1,
        max_value=1000000,
        value=10000
    )

    sorted_data = st.radio(
        "Is the dataset already sorted?",
        ["Yes", "No"]
    )

    priority = st.selectbox(
        "Your Priority",
        ["Speed", "Memory", "Simplicity"]
    )

    if st.button("Recommend Algorithm"):

        if operation == "Searching":
            if sorted_data == "Yes":
                recommendation = "Binary Search"
                reason = "The sorted data allows searching in O(log n) time."
            else:
                recommendation = "Linear Search"
                reason = "Linear Search works directly on unsorted data in O(n) time."

        elif size <= 20:
            recommendation = "Insertion Sort"
            reason = "Insertion Sort is simple and efficient for small datasets."
        elif priority == "Memory":
            recommendation = "Heap Sort"
            reason = "Heap Sort offers O(n log n) time with O(1) auxiliary space."
        elif priority == "Simplicity":
            recommendation = "Merge Sort"
            reason = "Merge Sort has predictable O(n log n) time complexity."
        else:
            recommendation = "Quick Sort"
            reason = "Quick Sort is often fast in practice, with average O(n log n) time."

        st.success(f"Recommended Algorithm: {recommendation}")
        st.write("Reason:", reason)

# ---------------- PERFORMANCE ANALYZER ----------------

elif page == "Performance Analyzer":

    st.title("📊 Performance Analyzer")

    n = np.arange(1, 101)

    df = pd.DataFrame({
        "Input Size": n,
        "O(1)": np.ones(100),
        "O(log n)": np.log2(n),
        "O(n)": n,
        "O(n log n)": n*np.log2(n),
        "O(n²)": n**2
    })

    selected = st.multiselect(
        "Select complexity curves",
        ["O(1)", "O(log n)", "O(n)", "O(n log n)", "O(n²)"],
        default=["O(log n)", "O(n)", "O(n log n)"]
    )

    fig = px.line(
        df,
        x="Input Size",
        y=selected,
        title="Theoretical Time Complexity Comparison"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.caption("These curves represent theoretical growth, not measured execution time.")

# ---------------- EXPERIMENT HISTORY ----------------

elif page == "Experiment History":

    st.title("📜 Experiment History")

    if st.session_state.history:
        df = pd.DataFrame(st.session_state.history)
        st.dataframe(df, use_container_width=True)

        st.download_button(
            "Download Experiment History",
            df.to_csv(index=False),
            file_name="experiment_history.csv",
            mime="text/csv"
        )

        if st.button("Clear History"):
            st.session_state.history = []
            st.rerun()
    else:
        st.info("No experiments yet. Run a sorting or searching experiment first.")

# ---------------- LEARN BIG O ----------------

elif page == "Learn Big-O":

    st.title("📚 Learn Big-O Notation")

    complexity = st.selectbox(
        "Choose Complexity",
        ["O(1)", "O(log n)", "O(n)", "O(n log n)", "O(n²)"]
    )

    explanations = {
        "O(1)": "Constant time: the operation takes approximately the same time regardless of input size.",
        "O(log n)": "Logarithmic time: the number of steps grows slowly as input size increases. Example: Binary Search.",
        "O(n)": "Linear time: the work grows proportionally with input size. Example: Linear Search.",
        "O(n log n)": "Linearithmic time: common in efficient sorting algorithms such as Merge Sort.",
        "O(n²)": "Quadratic time: work can grow with the square of input size. Example: Bubble Sort."
    }

    st.info(explanations[complexity])

    x = np.arange(1, 101)
    values = {
        "O(1)": np.ones(100),
        "O(log n)": np.log2(x),
        "O(n)": x,
        "O(n log n)": x*np.log2(x),
        "O(n²)": x**2
    }

    fig = px.line(
        x=x,
        y=values[complexity],
        labels={"x": "Input Size", "y": "Operations"},
        title=f"{complexity} Growth"
    )

    st.plotly_chart(fig, use_container_width=True)

