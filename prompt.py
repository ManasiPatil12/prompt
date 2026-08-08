import streamlit as st
from groq import Groq

client = Groq(api_key="YOUR_API_KEY")

st.set_page_config(page_title="Prompt Engineering Arena", page_icon="🧠")

st.title("🧠 Prompt Engineering Arena")
st.write("Enter a topic and compare different prompting techniques.")

topic = st.text_input(
    "Enter a Topic:",
    placeholder="Example: Artificial Intelligence"
)


generate_button = st.button("Generate Responses")

if generate_button:

    if topic == "":
        st.warning("Please enter a topic.")
    else:

        prompts = {
            "👨‍🏫 Teacher Prompt":
            f"You are an experienced teacher. Explain  clearly with definitions, examples, and key points.",

            "🧒 Grade 5 Prompt":
            f"Explain to a Grade 5 student using very simple words and one real-life example.",

            "🔬 Scientist Prompt":
            f"You are a scientist. Explain with scientific facts, technical details, and applications.",

            "📖 Storytelling Prompt":
            f"Explain as an interesting story that is easy to understand.",

            "💼 Interview Prompt":
            f"Explain if preparing a student for an interview. Include important interview questions and answers."
        }

        
        for title, prompt in prompts.items():

            with st.spinner(f"Generating {title}..."):

                response = client.chat.completions.create(
                    model="llama-3.3-70b-versatile",
                    messages=[
                        {"role": "user", "content": prompt}
                    ],
                    temperature=0.7,
                    max_tokens=300
                )

                output = response.choices[0].message.content

            st.success(title)

            st.text_area(
                title,
                value=output,
                height=220
            )

            st.markdown("---")