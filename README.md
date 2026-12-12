# 🛡️ BuildRight: The "Horizontal Layer of Truth" for AI Engineering

[![FastMemory](https://img.shields.io/badge/Powered%20By-FastMemory-blue?style=flat-square)](https://github.com/FastBuilderAI/memory)
[![Security](https://img.shields.io/badge/Security-OWASP--Top--10-red?style=flat-square)](https://owasp.org/www-project-top-ten/)
[![Architecture](https://img.shields.io/badge/Architecture-SOLID-green?style=flat-square)](https://en.wikipedia.org/wiki/SOLID)
[![Claude Plugin](https://img.shields.io/badge/Claude-Plugin%20Ready-purple?style=flat-square)](INSTALL.md)

**BuildRight** is an open-source set of engineering rules for AI coding agents. Your agent can read the rules as a file or look them up through an MCP server, and check code against them by name.

It gives your agent guidance. It doesn't analyse code by itself, and following it doesn't make a project compliant with any standard.

**[Browse the rules](https://fastbuilderai.github.io/buildright/)**

---

## 📽️ Ontological Architecture

![BuildRight rules as a sunburst chart](assets/v4_great_expansion.png)

### 📐 What's in it
BuildRight has 434 rules:
- **44 rules from established standards:** OWASP Top 10 (2021), 10 of the CWE Top 25, SOLID and clean code, the Twelve-Factor App, and logging and health checks.
- **390 starter rules:** three for each of 130 frameworks, platforms and practices, covering structure, security and performance. The wording is the same for each one, so replace the ones you rely on with your own team's rules.

```mermaid
graph TD
    A[Rules: JSON/XML] --> B(generate.py)
    B --> C{FastMemory Engine}
    B --> D[buildright.md: 434 rules]
    C --> E[buildright.json: rule graph]
    D --> F[AI agents and MCP server]
    E --> G[Sunburst dashboard]
```

---

## 🔌 Use it with your agent

Add the rules to your agent, then look them up by ID or keyword.

🛡️ **[INSTALLATION GUIDE (Claude / Cursor)](INSTALL.md)**

---

## 💼 License and support

BuildRight and the FastMemory engine it uses are both free under the **MIT License**, for any use and any size of company.

If your team wants help with deployment, integration or ongoing support, paid **enterprise support** is available. It's optional, and no feature depends on it. See [License and enterprise support](fastmemory-license.md).

---

## 📽️ Interactive Orbital Sunburst Dashboard

Explore all **434 rules** in a zoomable dashboard. Clone the repo and open the file in your browser. 

🔗 **[Launch Exploration Dashboard (index.html)](index.html)**

---

## 🛠️ Modularity

To add your own standards, drop any `.json` or `.xml` file into the `frameworks/` directory and rerun `generate.py`. BuildRight will automatically re-cluster the graph to include your custom logic.

---

## 🤖 Join the Era of Autonomous Engineering
BuildRight is the **Horizontal Layer of Truth** for the AI-assisted developer. Don't just build faster. Build **Right.**

🔗 **[Explore BuildRight on GitHub](https://github.com/FastBuilderAI/buildright)**
🛡️💻🧠
