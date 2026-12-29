import os
from dotenv import load_dotenv
from crewai import Agent, Task, Crew, Process, LLM
from tools import audit_website

load_dotenv()


# Cost-effective model tiering (Haiku 5.5 for cheap testing)
fast_llm = LLM(model="anthropic/claude-haiku-5-5", temperature=None)

TARGET_URL = "https://salesfeet.com/"  # Replace with your small test website
GOAL = "Audit this website, fix technical issues, optimize SEO/content, and draft launch ads."

# 1. Web Developer / Technical Issue Fixer Agent
web_dev = Agent(
    role="Web Developer & Technical SEO Engineer",
    goal="Audit the website and provide exact HTML/CSS/JS or CMS fixes for technical issues.",
    backstory="You inspect status codes, meta tags, canonicals, alt text, and site speed. Be concise.",
    tools=[audit_website],
    llm=fast_llm,
    max_iter=2,
    verbose=True
)

# 2. SEO & Content Marketer Agent
seo_content = Agent(
    role="SEO & Content Marketer",
    goal="Optimize on-page SEO, keywords, landing page copy, and AI-assisted blog ideas.",
    backstory="You turn technical audit data into high-converting, keyword-rich copy and meta tags.",
    llm=fast_llm,
    max_iter=2,
    verbose=True
)

# 3. Performance / Paid Ads Specialist Agent
paid_ads = Agent(
    role="Performance / Paid Ads Specialist",
    goal="Draft ROI-focused Google Ads, Meta Ads, and LinkedIn Ads campaigns for this site.",
    backstory="You create tight, high-CTR ad headlines, descriptions, and audience targeting.",
    llm=fast_llm,
    max_iter=2,
    verbose=True
)

# 4. Digital Marketing Executive / Associate Agent
dm_exec = Agent(
    role="Digital Marketing Executive",
    goal="Create day-to-day social media posts and a simple weekly reporting checklist.",
    backstory="You execute daily posting calendars and organize KPI tracking sheets cleanly.",
    llm=fast_llm,
    max_iter=2,
    verbose=True
)

# 5. Digital Marketing Manager (Final Synthesizer & Strategist)
dm_manager = Agent(
    role="Digital Marketing Manager",
    goal="Combine all outputs into one prioritized growth plan with budget/KPI targets.",
    backstory="You own multi-channel strategy and cut fluff to deliver clear executive actions.",
    llm=fast_llm,
    max_iter=2,
    verbose=True
)

# --- TASKS ---
task_dev = Task(
    description=f"Use the Lightweight Website Auditor tool on {TARGET_URL}. List technical issues found and write exact HTML/JSON-LD code fixes.",
    expected_output="A concise bullet list of technical bugs and ready-to-paste code fixes.",
    agent=web_dev
)

task_seo = Task(
    description="Based on the audit, write an improved Title Tag, Meta Description, H1, 3 target keywords, and 2 blog topics.",
    expected_output="On-page SEO upgrades and short content plan.",
    agent=seo_content
)

task_ads = Task(
    description="Draft 2 Google Search ads, 1 Meta ad, and 1 LinkedIn ad targeting ideal visitors for this website.",
    expected_output="Ready-to-launch ad copy with suggested targeting.",
    agent=paid_ads
)

task_exec = Task(
    description="Create 3 short social media posts supporting the site and a 1-paragraph weekly KPI reporting template.",
    expected_output="3 social posts and a reporting checklist.",
    agent=dm_exec
)

task_manager = Task(
    description=f"Review all outputs for {TARGET_URL} against the goal: '{GOAL}'. Produce a prioritized Top 5 Action Plan.",
    expected_output="A clean, prioritized executive summary with next steps.",
    agent=dm_manager
)

# --- RUN THE CREW ---
crew = Crew(
    agents=[web_dev, seo_content, paid_ads, dm_exec, dm_manager],
    tasks=[task_dev, task_seo, task_ads, task_exec, task_manager],
    process=Process.sequential,
    verbose=True
)

result = crew.kickoff()

print("\n\n=== FINAL MARKETING MANAGER REPORT ===\n")
print(result)
