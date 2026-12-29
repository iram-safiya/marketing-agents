import os
from dotenv import load_dotenv
from crewai import Agent, Task, Crew, Process, LLM
from tools import audit_website
from pdf_utils import save_report_as_pdf

load_dotenv()

fast_llm = LLM(
    model="anthropic/claude-haiku-5-5",
    temperature=None,
    additional_drop_params=["temperature"],
)

TARGET_URL = "https://salesfeet.com/"
GOAL = "Audit this website, fix technical issues, optimize SEO/content, and draft launch ads."

# --- AGENTS ---
web_dev = Agent(
    role="Web Developer & Technical SEO Engineer",
    goal="Audit the website and provide exact HTML/CSS/JS or CMS fixes for technical issues.",
    backstory="You inspect status codes, meta tags, canonicals, alt text, and site speed. Be concise.",
    tools=[audit_website],
    llm=fast_llm,
    max_iter=2,
    verbose=True
)

seo_content = Agent(
    role="SEO & Content Marketer",
    goal="Optimize on-page SEO, keywords, landing page copy, and AI-assisted blog ideas.",
    backstory="You turn technical audit data into high-converting, keyword-rich copy and meta tags.",
    llm=fast_llm,
    max_iter=2,
    verbose=True
)

paid_ads = Agent(
    role="Performance / Paid Ads Specialist",
    goal="Draft ROI-focused Google Ads, Meta Ads, and LinkedIn Ads campaigns for this site.",
    backstory="You create tight, high-CTR ad headlines, descriptions, and audience targeting.",
    llm=fast_llm,
    max_iter=2,
    verbose=True
)

dm_exec = Agent(
    role="Digital Marketing Executive",
    goal="Create day-to-day social media posts and a simple weekly reporting checklist.",
    backstory="You execute daily posting calendars and organize KPI tracking sheets cleanly.",
    llm=fast_llm,
    max_iter=2,
    verbose=True
)

dm_manager = Agent(
    role="Digital Marketing Manager",
    goal="Combine all outputs into one prioritized growth plan with budget/KPI targets.",
    backstory="You own multi-channel strategy and cut fluff to deliver clear executive actions.",
    llm=fast_llm,
    max_iter=2,
    verbose=True
)

# --- DEFINE PIPELINE STEPS ---
pipeline = [
    (
        web_dev,
        f"Use the Lightweight Website Auditor tool on {TARGET_URL}. List technical issues found and write exact HTML/JSON-LD code fixes.",
        "A concise bullet list of technical bugs and ready-to-paste code fixes."
    ),
    (
        seo_content,
        "Based on the previous audit report, write an improved Title Tag, Meta Description, H1, 3 target keywords, and 2 blog topics.",
        "On-page SEO upgrades and short content plan."
    ),
    (
        paid_ads,
        "Based on the previous reports, draft 2 Google Search ads, 1 Meta ad, and 1 LinkedIn ad targeting ideal visitors for this website.",
        "Ready-to-launch ad copy with suggested targeting."
    ),
    (
        dm_exec,
        "Based on the previous reports, create 3 short social media posts supporting the site and a 1-paragraph weekly KPI reporting template.",
        "3 social posts and a reporting checklist."
    ),
    (
        dm_manager,
        f"Review all previous outputs for {TARGET_URL} against the goal: '{GOAL}'. Produce a prioritized Top 5 Action Plan.",
        "A clean, prioritized executive summary with next steps."
    ),
]

# --- RUN STEP-BY-STEP WITH PDF EXPORT & HUMAN CONFIRMATION ---
previous_context = ""

for idx, (agent, description, expected_output) in enumerate(pipeline, start=1):
    print(f"\n{'='*60}")
    print(f"Step {idx}/{len(pipeline)} - Running: {agent.role}")
    print(f"{'='*60}")

    full_description = description
    if previous_context:
        full_description += f"\n\n--- PREVIOUS AGENT OUTPUTS ---\n{previous_context}"

    task = Task(
        description=full_description,
        expected_output=expected_output,
        agent=agent
    )

    step_crew = Crew(
        agents=[agent],
        tasks=[task],
        process=Process.sequential,
        verbose=True
    )

    result = step_crew.kickoff()
    output_text = str(result)

    # Save individual agent PDF
    pdf_path = save_report_as_pdf(agent.role, output_text)
    print(f"\n[PDF SAVED] {pdf_path}")

    # Append output to context for the next agent
    previous_context += f"\n\n### {agent.role} Report:\n{output_text}"

    # Ask for human confirmation before running the next agent
    if idx < len(pipeline):
        next_agent = pipeline[idx][0].role
        choice = input(
            f"\nReview the PDF at '{pdf_path}'.\n"
            f"Proceed to '{next_agent}'? (y/n): "
        ).strip().lower()

        if choice != "y":
            print("\nWorkflow paused/stopped by user. All completed PDFs are saved in the 'reports/' folder.")
            break
else:
    print("\nAll 5 agents completed! Check the 'reports/' folder for all generated PDFs.")
