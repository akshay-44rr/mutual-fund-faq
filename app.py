import streamlit as st

st.set_page_config(page_title="Mutual Fund Assistant", layout="centered")

st.title("💬 Mutual Fund FAQ Assistant")
st.write("Facts only. No investment advice.")

# 📚 Knowledge Base (RAG documents with 2–3 lines)
documents = [

    {
        "text": "SBI Bluechip Fund expense ratio is approximately 0.79% for the direct plan.\nIt may change periodically as updated by the AMC.\nRefer to official factsheets for latest updates.",
        "link": "https://www.sbimf.com/"
    },
    {
        "text": "SBI Bluechip Fund charges an exit load of 0.25% if redeemed within 30 days.\nNo exit load is applicable after this period.\nThis condition applies as per scheme documents.",
        "link": "https://www.sbimf.com/"
    },
    {
        "text": "SBI Bluechip Fund minimum SIP investment amount is ₹500.\nInvestments can be made monthly.\nAdditional investments follow AMC rules.",
        "link": "https://www.sbimf.com/"
    },
    {
        "text": "SBI Bluechip Fund risk level is classified as Very High.\nThis is based on SEBI riskometer guidelines.\nRisk levels may change periodically.",
        "link": "https://www.sebi.gov.in/"
    },

    {
        "text": "SBI Flexicap Fund expense ratio is approximately between 0.8% to 1.5%.\nIt may vary depending on plan type and updates.\nRefer to official documents for latest data.",
        "link": "https://www.sbimf.com/"
    },
    {
        "text": "SBI Flexicap Fund exit load varies as per scheme rules.\nGenerally applicable for short holding periods.\nRefer to official scheme document for details.",
        "link": "https://www.sbimf.com/"
    },
    {
        "text": "SBI Flexicap Fund minimum SIP investment amount is ₹500.\nInvestments can be made periodically.\nFurther conditions are defined by the AMC.",
        "link": "https://www.sbimf.com/"
    },

    {
        "text": "SBI ELSS Fund has a mandatory lock-in period of 3 years.\nRedemption is not allowed before this period.\nThis rule is defined by SEBI regulations.",
        "link": "https://www.amfiindia.com/"
    },
    {
        "text": "SBI ELSS Fund expense ratio is approximately between 0.8% to 1.5%.\nIt may vary depending on plan and updates.\nRefer to official factsheets for details.",
        "link": "https://www.sbimf.com/"
    },
    {
        "text": "SBI ELSS Fund minimum SIP investment amount is ₹500.\nInvestments are allowed monthly.\nAdditional rules are defined by AMC.",
        "link": "https://www.sbimf.com/"
    },
    {
        "text": "SBI ELSS Fund risk level is classified as Very High.\nThis is based on SEBI riskometer.\nRisk levels may change periodically.",
        "link": "https://www.sebi.gov.in/"
    },

    {
        "text": "ELSS mutual funds have a mandatory lock-in period of 3 years.\nThis applies to all ELSS schemes.\nIt is defined by SEBI regulations.",
        "link": "https://www.amfiindia.com/"
    },
    {
        "text": "Mutual fund investments are subject to market risks.\nInvestors should read all scheme documents carefully.\nThis is as per SEBI guidelines.",
        "link": "https://www.sebi.gov.in/"
    }
]

# 🚫 Refusal logic
def is_advice(question):
    q = question.lower()
    return "best" in q or "should i invest" in q or "which fund" in q

# 🔍 Retrieval logic (scoring system)
def retrieve(question):
    question = question.lower()
    scores = []

    for doc in documents:
        score = 0
        for word in question.split():
            if word in doc["text"].lower():
                score += 1
        scores.append((score, doc))

    scores.sort(reverse=True, key=lambda x: x[0])
    results = [doc for score, doc in scores if score > 0]

    return results[:1]

# 💬 Chat memory
if "chat" not in st.session_state:
    st.session_state.chat = []

# 🧾 Input
question = st.text_input("Ask your question")

if question:
    st.session_state.chat.append(("user", question))

    if is_advice(question):
        st.session_state.chat.append((
            "bot",
            "I can only provide factual information.\nPlease refer to official sources for guidance.\nNo investment advice is provided.",
            "https://www.amfiindia.com/"
        ))
    else:
        results = retrieve(question)

        if results:
            doc = results[0]
            st.session_state.chat.append(("bot", doc["text"], doc["link"]))
        else:
            st.session_state.chat.append((
                "bot",
                "Sorry, I only answer factual mutual fund questions.\nPlease ask about expense ratio, SIP, exit load, etc.\nNo advisory queries allowed.",
                ""
            ))

# 🖥️ Display chat
for msg in st.session_state.chat:
    if msg[0] == "user":
        st.write(f"🧑 You: {msg[1]}")
    else:
        st.write("🤖 Bot:")
        for line in msg[1].split("\n"):
            st.write(line)
        if msg[2]:
            st.write(f"🔗 Source: {msg[2]}")