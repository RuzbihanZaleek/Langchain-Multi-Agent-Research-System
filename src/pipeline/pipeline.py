from src.agents.agents import (
    build_search_agent,
    build_reader_agent,
    writer_chain,
    critic_chain
)


def run_research_pipeline(topic: str, progress_callback=None) -> dict:

    state = {}

    def update_progress(message):
        if progress_callback:
            progress_callback(message)

    # Step 1 - Search Agent
    update_progress("Step 1/4: Search Agent is searching the web...")

    search_agent = build_search_agent()
    search_result = search_agent.invoke({
        "messages": [
            ("user", f"Find recent, reliable and detailed information about: {topic}")
        ]
    })

    state["search_result"] = search_result["messages"][-1].content

    # Step 2 - Reader Agent
    update_progress("Step 2/4: Reader Agent is scraping top sources...")

    reader_agent = build_reader_agent()
    reader_result = reader_agent.invoke({
        "messages": [
            ("user",
             f"Based on the following search results about: {topic}, "
             f"pick the most relevant URL and scrape it for deeper content.\n\n"
             f"Search Results:\n{state['search_result'][:800]}")
        ]
    })

    state["scraped_content"] = reader_result["messages"][-1].content

    # Step 3 - Writer
    update_progress("Step 3/4: Writer is preparing the research report...")

    research_combined = (
        f"SEARCH RESULTS:\n{state['search_result']}\n\n"
        f"DETAILED SCRAPED CONTENT:\n{state['scraped_content']}"
    )

    state["report"] = writer_chain.invoke({
        "topic": topic,
        "research": research_combined
    })

    # Step 4 - Critic
    update_progress("Step 4/4: Critic is reviewing the report...")

    state["feedback"] = critic_chain.invoke({
        "report": state["report"]
    })

    update_progress("Research completed!")

    return state
