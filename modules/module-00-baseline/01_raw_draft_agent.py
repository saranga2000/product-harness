#!/usr/bin/env python3
"""
===============================================================================
PRODUCT HARNESS | MODULE 00: BASELINE SIGNAL SYNTHESIS
Script: 01_raw_draft_agent.py
===============================================================================

CORE PM PROBLEM:
----------------
As a Product Manager, you are constantly bombarded with raw, noisy, unstructured
signals: customer discovery call transcripts, angry Slack messages, support
tickets, executive emails, and weird feature requests.

Manual synthesis takes hours of copy-pasting, clustering, and drafting. Worse,
PMs often get anchor-biased by loud one-off requests rather than root problems.

AGENTIC SOLUTION (AI AGENT PRIMITIVE 101):
------------------------------------------
System Prompting & Role Constraints.
By constraining an LLM with:
1. A clear role persona (Principal B2B SaaS PM)
2. Strict product heuristics (Problem > Solution, Root Cause Analysis)
3. Noise-filtering rules (ignore outlier requests like OpenWeather integrations)
4. A battle-tested 1-pager PRD schema

We transform messy raw notes into a crisp, high-signal, executive-ready PRD draft.
===============================================================================
"""

import os
import sys
from pathlib import Path
from dotenv import load_dotenv

# -----------------------------------------------------------------------------
# 1. Environment & API Setup
# -----------------------------------------------------------------------------
# Find root .env file regardless of where the script is executed
current_dir = Path(__file__).resolve().parent
repo_root = current_dir.parent.parent
env_path = repo_root / ".env"

if env_path.exists():
    load_dotenv(dotenv_path=env_path)
else:
    load_dotenv()  # Fallback to local search

api_key = os.getenv("GEMINI_API_KEY")
if not api_key or api_key == "your_gemini_api_key_here":
    print("\n" + "=" * 70)
    print("❌ ERROR: GEMINI_API_KEY not found or using placeholder!")
    print("=" * 70)
    print("Please follow these steps:")
    print("1. Copy .env.example to .env in the repository root:")
    print("   cp .env.example .env")
    print("2. Add your Google Gemini API key from https://aistudio.google.com/:")
    print("   GEMINI_API_KEY=AIzaSy...")
    print("=" * 70 + "\n")
    sys.exit(1)

# Import the modern Google GenAI SDK
try:
    from google import genai
    from google.genai import types
except ImportError:
    print("\n❌ Missing dependency: google-genai")
    print("Please install requirements: pip install -r requirements.txt\n")
    sys.exit(1)


# -----------------------------------------------------------------------------
# 2. Define PM System Prompt & Role Constraints (The Agent's "Brain")
# -----------------------------------------------------------------------------
SYSTEM_INSTRUCTION = """
You are an elite Principal Product Manager at a high-growth B2B SaaS platform company.
You possess world-class product taste, deep systems thinking, and ruthless prioritization skills.

Your mission is to analyze raw, messy customer discovery interview notes and synthesize them into
a high-conviction, executive-ready One-Pager PRD (Product Requirements Document).

OPERATING PRINCIPLES & HEURISTICS:
1. Problem Over Solution: Distinguish between the symptoms/requested features (e.g. "build a Python IDE inside export dialog", "add weather data") and the fundamental root cause (e.g., synchronous timeout limits on large datasets, lack of secure asynchronous data delivery, compliance data leakage).
2. Filter Noise: Completely ignore irrelevant or low-signal one-off requests.
3. Quantify Business Impact: Connect technical friction to business metrics (Enterprise churn risk, ARR at stake, audit failures, wasted engineering/analyst hours).
4. Target Personas: Identify distinct user personas (e.g., Enterprise Data Engineer, Growth PM, Compliance/Security Officer) and their conflicting or aligned needs.
5. Structured Deliverable: Format your output strictly in Github-Flavored Markdown according to the One-Pager PRD structure below.

ONE-PAGER PRD STRUCTURE TO GENERATE:
# [PRD] <Concise, Impactful Project Title>

## 1. Executive Summary
- Brief 2-3 sentence overview of the core problem and proposed strategic solution.
- Target Customer & Business Impact (Estimated ARR impacted / retention risk).

## 2. Problem Statement & Root Cause Analysis
- Current User Friction (What fails today and why).
- Dangerous Workarounds Observed (e.g., bots scraping credentials, manual stitching).
- Root Cause vs. Surface Symptoms.

## 3. User Personas & Core Jobs-to-be-Done (JTBD)
- Persona 1 (Role, Pain, Core JTBD)
- Persona 2 (Role, Pain, Core JTBD)
- Persona 3 (Role, Pain, Core JTBD)

## 4. Key Requirements & Scope
### P0 - Must Have (MVP)
- Core architectural / functional requirements needed to unblock customers immediately.
### P1 - Should Have (Fast Follow)
- High-value enhancements for automation and compliance.
### Out of Scope (Explicitly Rejected / Noise Filtered)
- List specific customer suggestions that are rejected with brief PM rationale.

## 5. Success Metrics & Guardrails
- Leading Indicators (e.g., Export success rate, 504 error drop).
- Lagging Business Metrics (e.g., Enterprise renewal rate, support ticket volume).
- Guardrails (e.g., PII compliance, database load spikes).

## 6. Open Risks & Unknowns
- Key engineering or product decisions that require technical validation.
"""


def load_sample_notes(file_path: Path) -> str:
    """Reads raw customer discovery notes from disk."""
    if not file_path.exists():
        raise FileNotFoundError(f"Cannot find notes file at: {file_path}")
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()


def run_raw_draft_agent(notes_path: Path, output_path: Path, model_name: str = "gemini-2.5-flash"):
    """
    Executes the Module 00 Raw Draft Agent.
    
    Demonstrates:
    - Initializing GenAI Client
    - Setting system instructions
    - Applying low temperature for deterministic, analytical synthesis
    - Generating structured PRD markdown
    """
    print("=" * 70)
    print("🚀 PRODUCT HARNESS | MODULE 00: RAW SIGNAL SYNTHESIS AGENT")
    print("=" * 70)
    print(f"📄 Reading raw notes from : {notes_path.relative_to(repo_root)}")
    print(f"🤖 Target Model           : {model_name}")
    print(f"🎯 Output Destination     : {output_path.relative_to(repo_root)}")
    print("=" * 70)

    raw_notes = load_sample_notes(notes_path)
    print(f"\n[1/3] Loaded raw customer signal ({len(raw_notes)} chars)...")

    # Initialize Gemini Client
    client = genai.Client(api_key=api_key)

    user_prompt = f"""
Here are the raw, unedited customer discovery notes and Slack comments from our enterprise cohort:

--- BEGIN RAW CUSTOMER SIGNAL ---
{raw_notes}
--- END RAW CUSTOMER SIGNAL ---

Please synthesize these raw inputs and produce the comprehensive 1-Pager PRD following the instructions and schema in your system prompt.
"""

    print("[2/3] Running Raw Draft Agent with System Prompt constraints...")
    
    # Configure generation parameters
    config = types.GenerateContentConfig(
        system_instruction=SYSTEM_INSTRUCTION,
        temperature=0.2,  # Low temperature for analytical consistency & rigorous filtering
    )

    try:
        response = client.models.generate_content(
            model=model_name,
            contents=user_prompt,
            config=config,
        )
    except Exception as e:
        print(f"\n❌ API Error during generation: {e}")
        # Try fallback model if 2.5 is not accessible in user tier
        if "2.5" in model_name:
            fallback_model = "gemini-1.5-flash"
            print(f"🔄 Retrying with fallback model: {fallback_model}...")
            response = client.models.generate_content(
                model=fallback_model,
                contents=user_prompt,
                config=config,
            )
        else:
            raise e

    prd_content = response.text

    print(f"[3/3] PRD Generated ({len(prd_content)} chars). Writing to {output_path.name}...")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(prd_content)

    print("\n" + "=" * 70)
    print("✅ SUCCESS! 1-Pager PRD Draft created successfully.")
    print(f"📁 File location: {output_path}")
    print("=" * 70)
    print("\n--- PRD PREVIEW (First 25 lines) ---\n")
    for line in prd_content.splitlines()[:25]:
        print(line)
    print("\n... [View draft_prd.md for full document] ...\n")


if __name__ == "__main__":
    notes_file = current_dir / "sample_notes.txt"
    output_file = current_dir / "draft_prd.md"
    
    run_raw_draft_agent(notes_path=notes_file, output_path=output_file)
