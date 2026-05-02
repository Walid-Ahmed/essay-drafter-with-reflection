import w_utils
import config

# Step 1: Generate the initial draft essay
# Use the drafter prompt from config to create a first draft based on the topic
prompt = config.prompt_drafter.format(
        topic=config.topic
    )
print(prompt)
result = w_utils.call_model(config.model, prompt)
original_draft = result["text"]
print(original_draft)

# Step 2: Reflect on the draft
# Use the reflection prompt to critically evaluate the draft and provide feedback
prompt = config.reflection_prompt.format(
        draft=original_draft
    )
result = w_utils.call_model(config.model, prompt)
reflection = result["text"]
print(reflection)

# Step 3: Revise the draft based on reflection
# Use the revision prompt to incorporate the feedback and produce an improved version
prompt = config.revision_prompt.format(
        original_draft=original_draft,
        reflection=reflection
    )
revised_report = w_utils.call_model(config.model, prompt)

print(revised_report["text"])

