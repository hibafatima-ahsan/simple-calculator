# ⚖️ Mini Debate Club

A dead-simple AI debate simulator where 3 different "people" react to policies.

## 🎯 Features
- 3 unique AI personas (Farmer, Worker, Business Owner)
- Enter any policy and see instant reactions
- Simple sentiment detection (Support/Oppose/Neutral)
- Clean Streamlit interface

## 🚀 Quick Start

```bash
# Clone
git clone https://github.com/yourusername/mini-debate.git
cd mini-debate

# Setup
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install
pip install -r requirements.txt

# Add API key
echo "OPENAI_API_KEY=your_key_here" > .env

# Run
streamlit run app.py