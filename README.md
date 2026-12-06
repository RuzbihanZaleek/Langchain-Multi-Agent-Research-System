# LangChain Multi-Agent Research System

A multi-agent AI research assistant that searches the web, extracts relevant content from sources, writes a structured research report, and provides constructive critique.

**Live demo:** [https://langchain-multi-agent-research-system-5jq0.onrender.com](https://langchain-multi-agent-research-system-5jq0.onrender.com)

## Features

- 🔎 Searches the web for recent and reliable information
- 📖 Scrapes and extracts readable content from relevant articles and websites
- 📝 Generates a structured research report with key findings and sources
- 🧐 Reviews the report and returns a score, strengths, improvements, and verdict
- 📊 Displays progress and results through an interactive Streamlit interface
- 📥 Allows users to download the final report as a Markdown file

## Live Application

Try the deployed application here:

**[https://langchain-multi-agent-research-system-5jq0.onrender.com](https://langchain-multi-agent-research-system-5jq0.onrender.com)**

## How It Works

The application runs a four-step research pipeline:

1. **Search Agent** — Uses Tavily to find up to five relevant and recent web sources for the requested topic.
2. **Reader Agent** — Selects a useful source and extracts clean, readable content using Trafilatura, Readability, and BeautifulSoup.
3. **Writer Chain** — Uses GPT-4o mini to combine the search and scraped information into a detailed research report.
4. **Critic Chain** — Evaluates the report and provides a score, strengths, areas for improvement, and a final verdict.

```text
User Topic
    ↓
Search Agent (Tavily)
    ↓
Reader Agent (Web Scraping)
    ↓
Writer Chain (GPT-4o mini)
    ↓
Critic Chain (GPT-4o mini)
    ↓
Final Report + Critic Feedback
```

The Streamlit UI in `app.py` sends the topic to `src/pipeline/pipeline.py`, and that pipeline coordinates the agents and chains in `src/agents/agents.py` and the tools in `src/tools/tools.py`.

## Technologies Used

- **Python 3.11** — Core programming language
- **LangChain** — Agent and prompt orchestration
- **OpenAI GPT-4o mini** — Research writing and report critique
- **Tavily** — Real-time web search
- **Streamlit** — Interactive web interface
- **Trafilatura** — Main article content extraction
- **BeautifulSoup** — HTML parsing and fallback content extraction
- **Readability-LXML** — Fallback article extraction
- **Requests** — HTTP requests
- **python-dotenv** — Environment variable management

## Project Structure

```text
Langchain-Multi-Agent-Research-System/
├── app.py                  # Streamlit user interface
├── main.py                 # Example pipeline entry point
├── requirements.txt        # Python dependencies
├── src/
│   ├── agents/
│   │   └── agents.py       # Search, reader, writer, and critic definitions
│   ├── pipeline/
│   │   └── pipeline.py     # Multi-agent research workflow
│   └── tools/
│       └── tools.py        # Tavily search and web scraping tools
└── README.md
```

## Installation

### Prerequisites

- Python 3.11 or higher
- An OpenAI API key
- A Tavily API key
- Conda or Python virtual environment support

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd Langchain-Multi-Agent-Research-System
```

### 2. Create and activate a virtual environment

Using Conda:

```bash
conda create -n langagent python=3.11 -y
conda activate langagent
```

Or using Python virtual environments:

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

Activate it on macOS or Linux:

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
OPENAI_API_KEY=your_openai_api_key
TAVILY_API_KEY=your_tavily_api_key
```

> Never commit API keys or the `.env` file to source control.

## Run the Application

Start the Streamlit app:

```bash
streamlit run app.py
```

Open the local URL displayed by Streamlit, enter a research topic, and start the AI research pipeline.

You can also run the example pipeline directly:

```bash
python main.py
```

## Example Research Topics

- Latest developments in Generative AI
- The future of autonomous AI agents
- Recent advancements in large language models
- AI applications in healthcare
- The impact of AI on the software development job market

## Configuration

The application currently uses:

- **OpenAI model:** `gpt-4o-mini`
- **Temperature:** `0`
- **Maximum Tavily search results:** `5`
- **Maximum scraped content per source:** `5000` characters

These values can be changed in `src/agents/agents.py` and `src/tools/tools.py`.

## Contributing

Contributions are welcome.

1. Fork the repository.
2. Create a feature branch:
   ```bash
   git checkout -b feature/your-feature-name
   ```
3. Make your changes and test them locally.
4. Commit your changes:
   ```bash
   git commit -m "Add your feature description"
   ```
5. Push to your branch and open a pull request.

Please keep pull requests focused and include a clear description of the problem and solution.

## License

This project is licensed under the [Apache License 2.0](LICENSE).