# GrowthCrew AI — Multi-Agent Digital Marketing & Technical SEO System

A lightweight, cost-efficient multi-agent automation pipeline built with **Python**, **CrewAI**, and the **Anthropic Claude API**. Given any website URL and goal, a team of 5 specialized AI agents audits the site, generates ready-to-paste technical SEO code fixes, drafts multi-channel ad campaigns, and delivers a prioritized executive growth plan.

## Agent Architecture

1. **Web Developer & Technical SEO Engineer** — Uses a custom `BeautifulSoup` auditing tool to inspect HTTP status codes, title tags, meta descriptions, canonicals, H1s, and missing image `alt` text, then outputs exact HTML/JSON-LD fixes.
2. **SEO & Content Marketer** — Translates the audit into optimized meta tags, H1s, target keywords, and blog/content topics.
3. **Performance / Paid Ads Specialist** — Drafts ROI-focused ad copy and targeting suggestions for Google Ads, Meta Ads, and LinkedIn Ads.
4. **Digital Marketing Executive** — Creates supporting social media posts and a weekly KPI reporting checklist.
5. **Digital Marketing Manager** — Synthesizes all agent outputs into one prioritized Top 5 Action Plan.

## Token & Cost Optimization
* Uses **Claude Haiku** for fast, low-cost execution across worker agents (a fraction of a cent per test run).
* Custom scraper trims raw HTML/body text to ~2,500 characters before sending it to the LLM to prevent unnecessary token burn.
* Limits `max_iter=2` per agent with sequential orchestration for predictable, repeatable runs.

## Tech Stack
* **Framework:** CrewAI
* **LLM:** Anthropic Claude API (`claude-haiku-5-5`)
* **Scraping & Parsing:** `requests`, `BeautifulSoup4`
* **Config:** `python-dotenv`

## Quick Start

1. **Clone the repository**
   ```bash
   git clone [https://github.com/](https://github.com/)<your-username>/seo-marketing-multi-agent.git
   cd seo-marketing-multi-agent
