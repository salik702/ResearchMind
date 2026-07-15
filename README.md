<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0a0a16,50:2d1b69,100:1a1a3e&height=220&section=header&text=RESEARCHMIND&fontSize=58&fontColor=ffffff&animation=fadeIn&fontAlignY=35&desc=Multi-Agent%20AI%20Research%20System%20%E2%80%A2%20LangChain%20%2B%20Mistral%20%2B%20Tavily&descAlignY=55&descSize=18&descColor=a89bff" width="100%"/>

<a href="https://git.io/typing-svg">
  <img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=700&size=20&duration=2600&pause=700&color=6C5CFF&center=true&vCenter=true&repeat=true&width=750&height=50&lines=Four+Agents%2C+One+Research+Pipeline;Search+%E2%86%92+Read+%E2%86%92+Write+%E2%86%92+Critique;Source-Grounded%2C+Self-Reviewed+Reports;Built+on+LangChain+%2B+Mistral+AI" alt="Typing SVG" />
</a>

<br/>

<p>
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/LangChain-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white" />
  <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" />
  <img src="https://img.shields.io/badge/Mistral%20AI-FA520F?style=for-the-badge&logo=mistralai&logoColor=white" />
  <img src="https://img.shields.io/badge/Tavily-6C5CFF?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Open%20Source-💜-6C5CFF?style=for-the-badge" />
</p>

</div>

<br/>

## 📌 Overview

**ResearchMind** is a multi-agent AI research system that automates the entire research workflow end-to-end. Give it a topic, and four specialized agents take over — searching the live web, scraping the most relevant source, drafting a structured report, and critiquing that report for quality — with no manual steps in between.

> Built to demonstrate a real multi-agent orchestration pattern with LangChain: agent handoff, tool-calling with failure recovery, and a writer/critic loop — not just a single prompt-response wrapper.

<br/>

## ✨ Features

<table>
<tr>
<td width="50%" valign="top">

### 🔍 Search Agent
- Live web search via Tavily API
- Returns titles, URLs, and snippets
- Feeds every downstream agent with real sources

</td>
<td width="50%" valign="top">

### 📄 Reader Agent
- Scrapes the most relevant result for deep context
- Automatic retry across multiple URLs on failure
- Clear success/failure signaling — no silent errors

</td>
</tr>
<tr>
<td width="50%" valign="top">

### ✍️ Writer Chain
- Structured report: Introduction, Key Findings, Conclusion, Sources
- Source URLs extracted and guaranteed, not left to chance
- Grounded in real search + scrape data

</td>
<td width="50%" valign="top">

### 🧐 Critic Chain
- Independent scoring pass (X/10) on the finished report
- Strengths, gaps, and a one-line verdict
- Closes the loop — the system checks its own work

</td>
</tr>
</table>

<br/>

## 🧱 System Architecture

```mermaid
flowchart LR
    A["Research Topic"] --> B["Search Agent"]
    B -->|"Tavily results"| C["Reader Agent"]
    C -->|"scrape_url + retry on failure"| D["Writer Chain"]
    D -->|"draft report + sources"| E["Critic Chain"]
    E --> F["Report + Score + Feedback"]
```

<br/>

## 🛠️ Tech Stack

<p>
  <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white" />
  <img src="https://img.shields.io/badge/LangChain-1C3C3C?style=flat-square&logo=langchain&logoColor=white" />
  <img src="https://img.shields.io/badge/Mistral%20AI-FA520F?style=flat-square&logo=mistralai&logoColor=white" />
  <img src="https://img.shields.io/badge/Tavily-6C5CFF?style=flat-square" />
  <img src="https://img.shields.io/badge/BeautifulSoup-000000?style=flat-square" />
</p>

**Core techniques applied:** Multi-agent orchestration · Tool-calling with retry logic · Prompt engineering · Source-grounded generation · Writer/critic feedback loop

<br/>

## 📁 Project Structure

```
ResearchMind/
├── agents.py            # Agent builders, writer/critic chains, URL extraction
├── app.py               # Streamlit application (UI + pipeline runner)
├── pipeline.py          # CLI entry point for running the pipeline standalone
├── tools.py             # web_search (Tavily) + scrape_url (requests/BS4)
├── requirements.txt
├── .env.example
└── README.md
```

<br/>

## 🔧 Installation

This project uses **[uv](https://docs.astral.sh/uv/)** as the package manager.

```bash
git clone https://github.com/SalikAhmad702/ResearchMind.git
cd ResearchMind

uv venv
uv pip install -r requirements.txt
```

Create a `.env` file (see `.env.example`) with your API keys:
```
MISTRAL_API_KEY=your_api_key_here
TAVILY_API_KEY=your_api_key_here
```

Then run the app:
```bash
uv run streamlit run app.py
```

Or run the pipeline standalone from the terminal:
```bash
uv run python pipeline.py
```

<br/>

## 📖 Usage

| Action | Steps |
|---|---|
| **Start research** | Enter a topic in the input field → click *Run Research Pipeline* |
| **Track progress** | Watch the four pipeline nodes light up as each agent runs |
| **Read the report** | Open the *Report* tab once the pipeline finishes |
| **Check the critique** | Open the *Critique* tab for the score and feedback |
| **Inspect raw data** | *Search (raw)* and *Scraped (raw)* tabs show each agent's unprocessed output |
| **Download** | Use *Download Report (.md)* to save the report locally |

<br/>

## 📊 Core Components

| Component | Responsibility |
|---|---|
| `build_search_agent` | Wraps `web_search` (Tavily) in a tool-calling agent |
| `build_reader_agent` | Wraps `scrape_url`, retries across URLs on failure |
| `extract_urls` | Regex-extracts and de-duplicates source URLs so they always reach the report |
| `writer_chain` | Drafts the structured report from search + scraped data |
| `critic_chain` | Scores and reviews the finished report |

<br/>

## 🗺️ Roadmap

- [x] Search → Read → Write → Critique pipeline
- [x] Retry logic for failed scrapes
- [x] Guaranteed source-URL propagation to the final report
- [ ] Multi-source scraping (not just one URL per run)
- [ ] Conversation memory across follow-up research
- [ ] Export to PDF/DOCX in addition to Markdown
- [ ] Deployment guide (Streamlit Cloud / Docker)

<br/>

## 🤝 Contributing

Contributions are welcome — especially multi-source scraping, evaluation metrics for report quality, and streaming output.

```bash
git checkout -b feature/your-improvement
git commit -m "feat: describe your change"
git push origin feature/your-improvement
```
Then open a pull request.

<br/>

## 📄 License

This project is **free and open source** — no license restrictions.

- ✅ Free to use, modify, and distribute
- ✅ Free for personal, academic, and commercial use
- ✅ No attribution required
- ⚠️ Provided "as-is" without warranty

---

<img src="https://raw.githubusercontent.com/andreasbm/readme/master/assets/lines/rainbow.png" width="100%"/>

## 📧 Let's Connect

<div align="center">

<h3>Built with obsession by <b>Salik Ahmad</b> 🤖</h3>

<p>
  <a href="https://salikahmad.vercel.app/" target="_blank">
    <img src="https://img.shields.io/badge/Website-salikahmad.vercel.app-6C5CFF?style=for-the-badge&logo=vercel&logoColor=white&labelColor=0a0a16" />
  </a>
  <a href="https://www.linkedin.com/in/salik-ahmad-programmer/" target="_blank">
    <img src="https://img.shields.io/badge/LinkedIn-Salik%20Ahmad-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white&labelColor=0a0a16" />
  </a>
  <a href="https://www.kaggle.com/salikahmad702" target="_blank">
    <img src="https://img.shields.io/badge/Kaggle-salikahmad702-20BEFF?style=for-the-badge&logo=kaggle&logoColor=white&labelColor=0a0a16" />
  </a>
  <a href="https://github.com/SalikAhmad702" target="_blank">
    <img src="https://img.shields.io/badge/GitHub-SalikAhmad702-181717?style=for-the-badge&logo=github&logoColor=white&labelColor=0a0a16" />
  </a>
</p>

<br/>

<a href="https://salikahmad.vercel.app/">
  <img src="https://readme-typing-svg.herokuapp.com?font=JetBrains+Mono&size=14&duration=4000&pause=1000&color=6C5CFF&center=true&vCenter=true&width=700&lines=AI%2FML+Engineer;Copyright+©+2026+Salik+Ahmad.+All+rights+reserved." alt="Footer Typing" />
</a>

<br/><br/>

<img src="https://capsule-render.vercel.app/api?type=shark&color=0:0a0a16,50:2d1b69,100:1a1a3e&height=140&section=footer" width="100%"/>

</div>
