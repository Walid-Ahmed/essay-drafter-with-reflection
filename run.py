import w_utils
import config
# generate_draft
prompt = config.prompt_drafter.format(
        topic=config.topic
    )
print(prompt)
result=w_utils.call_model(config.model,prompt)
original_draft=result["text"]
print(original_draft)
# Get a response from the LLM by creating a chat with the client.

prompt = config.reflection_prompt.format(
        draft=original_draft
    )
result=w_utils.call_model(config.model,prompt)
reflection=result["text"]
print(reflection)


prompt=config.revision_prompt.format(
original_draft=original_draft,
reflection=reflection)
revised_report=w_utils.call_model(config.model,prompt)

print(revised_report["text"])

