# Module 00: Baseline signal synthesis (learning material)

A single-prompt Python script that turns messy customer notes into a draft PRD. It is the "before" picture for the Product Harness curriculum, not part of the harness itself.


## 1. Prerequisites
- **Python 3.10+**
- A **Google Gemini API Key** (Free tier available at [Google AI Studio](https://aistudio.google.com/))

## 2. Installation

```bash
# 1. Clone the repository
git clone https://github.com/saranga2000/product-harness.git
cd product-harness

# 2. Create and activate a virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# 3. Install required dependencies
pip install -r requirements.txt
```

## 3. Configure API Credentials

Copy the `.env.example` file to `.env` and add your Gemini API key:

```bash
cp .env.example .env
```

Edit `.env`:
```env
GEMINI_API_KEY=AIzaSyYourActualKeyHere
```

## 4. Run Module 00 (Baseline Signal Synthesis)

Run the initial agent to synthesize messy customer notes into your first 1-pager PRD:

```bash
python learn/module-00-baseline/01_raw_draft_agent.py
```

The agent will read `sample_notes.txt`, filter out distractions, perform root cause analysis, and output `draft_prd.md`.
