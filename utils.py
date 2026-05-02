
# Utility file for essay drafting prompts
# This file contains alternative or additional prompt configurations

# The topic for the essay
topic = "Artificial Intelligence in Education"

# Prompt for generating the initial draft essay using f-string formatting
prompt_drafter = f"""
You are an expert academic writer.

Write a complete, well-structured essay about the following topic:

Topic: {topic}

Requirements:
- Length: 800–1200 words
- Include a clear title
- Include:
  1. Introduction with a strong thesis statement
  2. 3–5 body paragraphs with evidence, examples, and analysis
  3. Conclusion that summarizes key points and offers insight
- Use formal academic English
- Make transitions between paragraphs smooth
- Avoid bullet points; write in full essay format
- Be original, coherent, and logically organized

Generate the complete essay now.
"""