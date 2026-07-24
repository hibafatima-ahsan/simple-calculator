import os
import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv

# Load API key
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# ============================================
# AGENT PERSONAS (Simple & Clear)
# ============================================

AGENTS = {
    "farmer": {
        "name": "🌾 Farmer Elena",
        "prompt": """You are Elena, a small farmer.
        You care about: low costs, water access, and keeping your farm running.
        You worry about: rising prices and government regulations.
        Respond in 2-3 sentences from YOUR perspective."""
    },
    "worker": {
        "name": "🏭 Worker James",
        "prompt": """You are James, a factory worker with two kids.
        You care about: job security, fair wages, and safe working conditions.
        You worry about: losing your job to automation or factory closures.
        Respond in 2-3 sentences from YOUR perspective."""
    },
    "business": {
        "name": "🏪 Business Owner Aisha",
        "prompt": """You are Aisha, who owns a small store.
        You care about: making profit, low taxes, and keeping your business running.
        You worry about: high costs and government interference.
        Respond in 2-3 sentences from YOUR perspective."""
    }
}

# ============================================
# FUNCTION TO GET AGENT RESPONSE
# ============================================

def get_agent_response(agent_id, policy_text):
    """Get response from a single agent"""
    
    agent = AGENTS[agent_id]
    
    messages = [
        {"role": "system", "content": agent["prompt"]},
        {"role": "user", "content": f"Policy: {policy_text}\n\nDo you support or oppose this? Why?"}
    ]
    
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",  # Cheap and fast
            messages=messages,
            temperature=0.7,
            max_tokens=150
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error: {str(e)}"

# ============================================
# STREAMLIT UI
# ============================================

st.set_page_config(page_title="Mini Debate Club", page_icon="⚖️")

st.title("⚖️ Mini Debate Club")
st.caption("See how different people react to the same policy")

# Input
policy = st.text_area(
    "📝 Enter a policy or proposal:",
    placeholder="e.g., 'Increase minimum wage to $15 per hour'",
    height=100
)

# Button
if st.button("🚀 Start Debate", type="primary"):
    if not policy.strip():
        st.warning("Please enter a policy first!")
    else:
        with st.spinner("Agents are thinking..."):
            st.divider()
            st.subheader("💬 Debate Results")
            
            # Get responses from all agents
            for agent_id in AGENTS:
                with st.chat_message("assistant"):
                    st.write(f"**{AGENTS[agent_id]['name']}**")
                    
                    response = get_agent_response(agent_id, policy)
                    st.write(response)
                    
                    # Simple sentiment detection
                    if "support" in response.lower():
                        st.success("✅ Supports")
                    elif "oppose" in response.lower():
                        st.error("❌ Opposes")
                    else:
                        st.warning("⚪ Mixed/Neutral")

# ============================================
# SIDEBAR INFO
# ============================================

with st.sidebar:
    st.header("👥 Who's Debating?")
    
    for agent_id, agent in AGENTS.items():
        st.write(f"**{agent['name']}**")
        st.caption(agent["prompt"].split("\n")[1] if "\n" in agent["prompt"] else "")
        st.divider()
    
    st.header("📚 Sample Policies")
    st.code("Ban all single-use plastics")
    st.code("Increase taxes on the rich")
    st.code("Build a new highway")
    st.code("Free college tuition")
    
    st.divider()
    st.caption("⚡ Powered by GPT-4o-mini")