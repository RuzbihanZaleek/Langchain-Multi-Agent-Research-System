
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

st.title("🔬 AI Research Assistant")

st.markdown(
    "An AI-powered multi-agent system that searches, "
    "reads, writes, and reviews research reports."
)

st.divider()


# -----------------------------
# User Input
# -----------------------------

topic = st.text_input(
    "Enter your research topic",
    placeholder="e.g. Latest developments in Generative AI"
)

run_button = st.button(
    "🚀 Run Research",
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

