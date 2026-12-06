
import streamlit as st

from src.pipeline.pipeline import run_research_pipeline


# -----------------------------
# Page Configuration
# -----------------------------

st.set_page_config(
    page_title="AI Research Assistant",
    page_icon="🔬",
    layout="wide"
)


# -----------------------------
# Session State
# -----------------------------

if "research_result" not in st.session_state:
    st.session_state.research_result = None


# -----------------------------
# Header
# -----------------------------

st.markdown(
    """
    <div style="text-align:center; padding: 25px 0 15px 0;">
        <h1 style="font-size: 38px; margin-bottom: 5px;">
            🔬 AI Research Assistant
        </h1>
        <p style="font-size: 16px; color: #888;">
            Explore any topic with AI-powered research agents.
            Search, analyze, write and review — all in one place.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

st.divider()


# -----------------------------
# Research Topic Input
# -----------------------------

st.markdown("### 💡 What would you like to research?")

# Suggested topics
suggested_topics = [
    "Latest developments in Generative AI",
    "Future of Autonomous AI Agents",
    "Advancements in Large Language Models",
    "AI applications in healthcare"
]

if "topic" not in st.session_state:
    st.session_state.topic = ""

st.markdown(
    """
    <style>
    div[data-testid="stTextArea"] textarea {
        border-radius: 12px;
        font-size: 16px;
        padding: 15px;
    }

    div.stButton > button[kind="primary"] {
        border-radius: 10px;
        height: 48px;
        font-size: 16px;
        font-weight: 600;
    }
    </style>
    """,
    unsafe_allow_html=True
)

topic = st.text_area(
    "Research Topic",
    value=st.session_state.topic,
    placeholder=(
        "Enter your research topic here...\n\n"
        "Example: How are AI agents transforming software development?"
    ),
    height=110,
    label_visibility="collapsed",
    key="research_topic"
)

st.caption("Or try one of these suggested topics:")

cols = st.columns(4)

for i, suggestion in enumerate(suggested_topics):
    with cols[i]:
        if st.button(
            suggestion,
            key=f"suggestion_{i}",
            use_container_width=True
        ):
            st.session_state.research_topic = suggestion
            st.rerun()


# -----------------------------
# Run Research Button
# -----------------------------

st.write("")

col1, col2, col3 = st.columns([1, 2, 1])

with col2:
    run_button = st.button(
        "🚀  Start AI Research",
        type="primary",
        use_container_width=True
    )


# -----------------------------
# Run Research Pipeline
# -----------------------------

if run_button:

    if not topic.strip():
        st.warning("Please enter a research topic.")

    else:

        st.session_state.research_result = None

        status_container = st.status(
            "Initializing research agents...",
            expanded=True
        )

        progress_bar = st.progress(0)

        steps = {
            "Step 1/4": 0.25,
            "Step 2/4": 0.50,
            "Step 3/4": 0.75,
            "Step 4/4": 0.90,
            "Research completed!": 1.0
        }

        def update_progress(message):

            status_container.write(message)

            for step, value in steps.items():
                if message.startswith(step):
                    progress_bar.progress(value)
                    break

            if message == "Research completed!":
                status_container.update(
                    label="Research completed successfully!",
                    state="complete",
                    expanded=False
                )

        try:

            with st.spinner("AI agents are working..."):

                result = run_research_pipeline(
                    topic,
                    progress_callback=update_progress
                )

            progress_bar.progress(1.0)

            st.session_state.research_result = result

            st.success("Research report generated successfully!")

        except Exception as e:

            status_container.update(
                label="Research failed!",
                state="error",
                expanded=True
            )

            st.error(f"An error occurred: {str(e)}")


# -----------------------------
# Display Results
# -----------------------------

if st.session_state.research_result:

    result = st.session_state.research_result

    st.divider()

    st.header("📊 Research Results")

    st.caption(f"Research Topic: {topic}")

    # Results in tabs
    tab1, tab2, tab3, tab4 = st.tabs([
        "🔎 Search Results",
        "📖 Scraped Content",
        "📝 Final Report",
        "🧐 Critic Feedback"
    ])

    with tab1:
        st.subheader("Web Search Results")

        st.markdown(result["search_result"])

    with tab2:
        st.subheader("Extracted Website Content")

        st.markdown(result["scraped_content"])

    with tab3:
        st.subheader("Research Report")

        report = result["report"]

        if hasattr(report, "content"):
            report = report.content

        st.markdown(report)

        st.download_button(
            label="📥 Download Research Report",
            data=str(report),
            file_name="research_report.md",
            mime="text/markdown",
            use_container_width=True
        )

    with tab4:
        st.subheader("Critic Review")

        feedback = result["feedback"]

        if hasattr(feedback, "content"):
            feedback = feedback.content

        st.markdown(feedback)

