# Configuration file for the Essay Drafter with Reflection project
# This file contains the topic, model settings, and prompts used in the essay generation process

# The topic for the essay
topic = "Artificial Intelligence in Education"

# Prompt for generating the initial draft essay
# This instructs the AI to write a complete, structured essay on the given topic
prompt_drafter = """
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

# Prompt for reflecting on the draft essay
# This asks the AI to critically evaluate the draft and provide constructive feedback
reflection_prompt = """
You are an expert writing reviewer and editor.

Below is a draft essay:

{draft}

Your task is to critically evaluate this essay and provide constructive feedback.

Focus on the following dimensions:

1. Structure
- Is the essay logically organized?
- Does it have a clear introduction, coherent body paragraphs, and an effective conclusion?
- Are transitions between ideas smooth?

2. Clarity
- Are ideas clearly expressed?
- Are any sentences confusing, vague, or overly complex?
- Are technical or important concepts explained well?

3. Strength of Argument
- Is the thesis clear and defensible?
- Are arguments supported with sufficient evidence, examples, or reasoning?
- Are there weak claims, logical gaps, or unsupported assertions?

4. Writing Style
- Is the writing concise, engaging, and academically appropriate?
- Are there grammar, wording, repetition, or tone issues?
- Are there awkward or inefficient sentences?

Instructions:
- Be critical but constructive.
- Identify both strengths and weaknesses.
- Provide specific examples from the essay when possible.
- Suggest concrete improvements.

Return your response in the following format:

## Overall Assessment
(2–4 sentences)

## Strengths
- ...

## Areas for Improvement
- ...

## Specific Revision Suggestions
- ...

## Final Score
Score: X/10
Brief justification.
"""

# Prompt for revising the essay based on the reflection feedback
# This instructs the AI to address all critiques and produce an improved version
revision_prompt = """
You are an expert academic writer and editor.

You are given two inputs:

## Original Draft
{original_draft}

## Critical Reflection
{reflection}

Your task is to revise the original essay by explicitly addressing the feedback provided in the critical reflection.

Revision process:

Step 1: Carefully analyze every point raised in the reflection.
Step 2: Identify weaknesses in the original draft related to:
- Structure
- Clarity
- Strength of argument
- Writing style
- Grammar and coherence

Step 3: Revise the essay so that every major critique from the reflection is addressed.

Important requirements:
- Do not ignore any major criticism from the reflection.
- If the reflection identifies weak arguments, strengthen them with better reasoning or examples.
- If the reflection identifies structural issues, reorganize sections as needed.
- If the reflection identifies unclear writing, rewrite for clarity and precision.
- If the reflection identifies style or grammar issues, fully correct them.
- Preserve the core intent of the original essay while substantially improving quality.

Before writing the revised essay, internally map each major feedback point to a specific revision. Then apply those revisions.

Return only the final revised essay.
"""

# The AI model to use for generating responses
model = "gpt-4o-mini"
