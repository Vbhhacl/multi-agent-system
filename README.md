# Multi-Agent AI Research System

> **Four specialized AI agents collaborate — searching, scraping, writing, and critiquing — to deliver a polished research report on any topic.**

![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![LangChain](https://img.shields.io/badge/langchain-0.2%2B-orange)
![Streamlit](https://img.shields.io/badge/streamlit-1.28%2B-red)
![Mistral AI](https://img.shields.io/badge/mistral--ai-mistral--small-blue)
![License](https://img.shields.io/badge/license-MIT-lightgrey)

---

## 🧠 Overview

ResearchMind is an end-to-end **multi-agent research pipeline** that automates the entire research workflow:

1. **Search Agent** — Searches the web for recent, reliable information on your topic.
2. **Reader Agent** — Picks the most relevant URLs and scrapes their full content.
3. **Writer Chain** — Synthesises search + scraped data into a structured, professional report.
4. **Critic Chain** — Reviews the report, scores it, and provides actionable feedback.

The system is built with **LangChain**, uses **Mistral Small** as its LLM backbone, and offers both a **CLI interface** (`pipeline.py`) and a rich **Streamlit web UI** (`app.py`).

---

## ✨ Features

| Feature | Description |
|---|---|
| 🔍 **Intelligent Web Search** | Uses Tavily API for targeted, high-quality search results |
| 📄 **Deep Content Scraping** | BeautifulSoup-based scraper extracts clean text from articles |
| ✍️ **Professional Report Writing** | Structured reports with Introduction, Key Findings, Conclusion, and Sources |
| 🧐 **AI-Powered Critiquing** | Scores your report 1–10 with strengths, weaknesses, and a verdict |
| 🖥️ **Dual Interface** | Web UI (Streamlit) + Command-line (CLI) |
| 🎨 **Beautiful Dark-Themed UI** | Custom CSS with Syne + DM Sans typography, gradient accents, and step-based pipeline visualization |
| ⬇️ **Downloadable Reports** | Export final reports as Markdown files |
| 🌐 **Async-Ready Stack** | Built with modern async-capable libraries (aiohttp, httpx) |

---

## 🏗️ Architecture

```
                    ┌─────────────────┐
                    │   User Input     │
                    │  (topic query)   │
                    └────────┬────────┘
                             │
                    ┌────────▼────────┐
                    │  Search Agent   │  ← Tavily Web Search
                    │  (Mistral Small) │
                    └────────┬────────┘
                             │
                    ┌────────▼────────┐
                    │  Reader Agent   │  ← URL Scraping (BeautifulSoup)
                    │  (Mistral Small) │
                    └────────┬────────┘
                             │
                    ┌────────▼────────┐
                    │  Writer Chain   │  ← Synthesises → Structured Report
                    │  (Mistral Small) │
                    └────────┬────────┘
                             │
                    ┌────────▼────────┐
                    │  Critic Chain   │  ← Evaluates & Scores Report
                    │  (Mistral Small) │
                    └────────┬────────┘
                             │
                    ┌────────▼────────┐
                    │   Final Output  │
                    │  Report + Score │
                    └─────────────────┘
```

### Agent & Chain Details

| Component | Type | Model | Purpose |
|---|---|---|---|
| **Search Agent** | LangChain Agent | Mistral Small | Invokes `web_search` tool to find recent info |
| **Reader Agent** | LangChain Agent | Mistral Small | Invokes `scrape_url` tool to extract deep content |
| **Writer Chain** | LCEL Chain | Mistral Small | Drafts a structured research report |
| **Critic Chain** | LCEL Chain | Mistral Small | Scores and reviews the report |

---

## 🚀 Getting Started

### Prerequisites

- Python **3.10+**
- A **Mistral AI API key** (set as `MISTRAL_API_KEY`; `MISTRALAI_API_KEY` is also accepted)
- A **Tavily API key** (set as `TAVILY_API_KEY`) — [Get one free](https://tavily.com/)

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/yourusername/researchmind.git
cd researchmind

# 2. Create and activate a virtual environment (recommended)
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Set up environment variables
# Create a .env file in the project root:
echo "MISTRAL_API_KEY=your-mistral-key-here" >> .env
echo "TAVILY_API_KEY=your-tavily-key-here" >> .env
```

### Usage

#### 🖥️ Web UI (Recommended)

```bash
streamlit run app.py
```

Then open the URL shown in your terminal (usually `http://localhost:8501`), enter a topic, and click **Run Research Pipeline**.
> If you change or add `.env`, restart Streamlit so the new environment variables are loaded.
#### ⌨️ Command-Line Interface

```bash
python pipeline.py
```

You'll be prompted to enter a research topic. The pipeline will execute step-by-step and print results to your terminal.

---

## 📁 Project Structure

```
researchmind/
│
├── agents.py           # LangChain agents (search, reader) and chains (writer, critic)
├── app.py              # Streamlit web UI with custom dark theme
├── pipeline.py         # CLI pipeline that orchestrates the full research workflow
├── tools.py            # LangChain tools: Tavily search + BeautifulSoup scraping
├── requirements.txt    # Python dependencies
├── .env                # Environment variables (create this, git-ignored)
├── .gitignore          # Git ignore rules
└── README.md           # This file
```

---

## 🛠️ Tools & Dependencies

| Library | Purpose |
|---|---|
| [LangChain](https://github.com/langchain-ai/langchain) | Agent orchestration, tool binding, LCEL chains |
| [LangChain-MistralAI](https://python.langchain.com/docs/integrations/llms/mistralai/) | Mistral Small integration |
| [Tavily Python](https://docs.tavily.com/) | High-quality web search API |
| [BeautifulSoup4](https://www.crummy.com/software/BeautifulSoup/) | HTML parsing and content extraction |
| [Streamlit](https://streamlit.io/) | Interactive web UI |
| [python-dotenv](https://github.com/theskumar/python-dotenv) | Environment variable management |
| [Rich](https://github.com/Textualize/rich) | Beautiful terminal output |
| [tiktoken](https://github.com/openai/tiktoken) | Token counting |
| [tenacity](https://github.com/jd/tenacity) | Retry logic for robustness |
| [Pydantic](https://docs.pydantic.dev/) | Typing and validation |
| [aiohttp](https://docs.aiohttp.org/) | Async HTTP support |

---

## 🎨 UI Theme

The Streamlit UI features a custom dark theme with:

- **Dark space-like background** with radial gradient accents
- **Syne** (headings), **DM Sans** (body), and **DM Mono** (labels/code) typography
- **Orange gradient accent** (#ff8c32 → #ff5a1a)
- Animated **pipeline step cards** with waiting → running → done states
- **Expander panels** for raw search/scraped data
- Clean **report and feedback panels**

---

## 🔧 Configuration

All configuration is done via environment variables in a `.env` file:

```env
MISTRAL_API_KEY=mr-...                # Required: Your Mistral AI API key
TAVILY_API_KEY=tvly-...                # Required: Your Tavily API key
```

You can also adjust the LLM model and temperature in `agents.py`:

```python
llm = ChatMistralAI(model="mistral-small-latest", temperature=0)
```

---

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Ideas for Enhancement

- [ ] Add support for multiple LLM providers (Anthropic, Gemini, etc.)
- [ ] Implement RAG (Retrieval-Augmented Generation) with vector storage
- [ ] Add PDF/Word report export
- [ ] Support for custom source inclusion/exclusion
- [ ] Add caching layer to avoid redundant searches
- [ ] Multi-language report generation
- [ ] Add comparative analysis for multiple topics

---

## 📄 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgements

- [LangChain](https://github.com/langchain-ai/langchain) for the incredible agent framework
- [Mistral AI](https://mistral.ai/) for the Mistral Small LLM
- [Tavily](https://tavily.com/) for the search API
- [Streamlit](https://streamlit.io/) for making beautiful data apps easy

---

<p align="center">
Made with 🔬 and 🤖
</p>

