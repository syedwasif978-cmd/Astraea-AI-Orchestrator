# Astraea AI Orchestrator 🌌

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![Architecture: Autonomous](https://img.shields.io/badge/Architecture-Autonomous-red.svg)]()
[![Framework: Astraea](https://img.shields.io/badge/Framework-Astraea-green.svg)]()

> **Astraea AI Orchestrator** is a production-grade, autonomous task orchestration framework designed to bridge the gap between complex goal-setting and deterministic execution. Built for scalability and extensibility, it empowers developers to create self-healing, agentic workflows with ease.

---

## 🚀 Key Features

-   **Autonomous Goal Decomposition**: High-level objectives are automatically broken down into executable tasks.
-   **Dynamic Function Registration**: Seamlessly register and discover new capabilities at runtime using the Astraea registry.
-   **Context-Aware Execution**: Advanced state management ensures agents maintain relevant context across long-running workflows.
-   **Enterprise Dashboard**: A real-time, high-performance UI for monitoring agent activity and function health.
-   **Plugin Architecture**: Native support for major platforms including Airtable, Firecrawl, E2B, and more.

---

## 🏗 System Architecture

```mermaid
graph TD
    User([User Objective]) --> Orchestrator[Astraea Orchestrator]
    Orchestrator --> TaskManager[Task Decomposition Engine]
    TaskManager --> Queue[Priority Task Queue]
    Queue --> Executor{Function Executor}
    Executor --> LocalFunc[Local Functions]
    Executor --> ExternalAPI[External Plugins]
    Executor --> LLM[LLM Reasoning Engine]
    LLM --> Result[Outcome Verification]
    Result --> Orchestrator
    Executor --> DB[(Astraea State Registry)]
```

---

## 🛠 Getting Started

### Prerequisites

-   Python 3.10 or higher
-   OpenAI API Key (or compatible LLM provider)

### Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/Astraea-ai-orchestrator.git
cd Astraea-ai-orchestrator

# Install dependencies (using Poetry)
poetry install

# Alternatively, using pip
pip install -r requirements.txt
```

### Configuration

Create a `.env` file in the root directory:

```env
OPENAI_API_KEY=your_api_key_here
PORT=8080
LOG_LEVEL=INFO
```

### Running the Orchestrator

```bash
python run.py
```

Launch the dashboard at `http://localhost:8080/ui`

---

## 🧩 Extension & Plugins

Astraea supports a wide range of enterprise plugins out of the box:

| Plugin | Description | Use Case |
| :--- | :--- | :--- |
| **Firecrawl** | Web scraping & crawling | Market research, data extraction |
| **E2B** | Sandboxed code execution | Safe python/js execution |
| **Airtable** | No-code database sync | Workflow automation |
| **SerpApi** | Google Search integration | Real-time information retrieval |

---

## 🛡 Security & Compliance

Astraea AI is built with security as a first-class citizen:
-   **Secret Masking**: All keys registered in the framework are encrypted at rest.
-   **Sandbox Integration**: Native support for E2B environments to isolate code execution.
-   **Audit Logging**: Every task execution and function call is logged for compliance.

---

## 🤝 Contributing

We welcome contributions from the community! Please read our [Contributing Guidelines](CONTRIBUTING.md) and [Code of Conduct](CODE_OF_CONDUCT.md) before submitting pull requests.

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

<p align="center">
  Built with ❤️ by the Astraea Open Source Team
</p>
