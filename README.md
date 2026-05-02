# Essay Drafter with Reflection

An AI-powered tool that generates academic essays through a three-step process: drafting, reflection, and revision. This project uses large language models (LLMs) to create high-quality essays with built-in self-improvement mechanisms.

## Workflow

The essay drafting process follows these steps:

```mermaid
flowchart TD
    A[Topic Input] --> B[Draft Generation]
    B --> C[Reflection & Feedback]
    C --> D[Revision Based on Feedback]
    D --> E[Final Revised Essay]

    style A fill:#e1f5fe
    style B fill:#f3e5f5
    style C fill:#fff3e0
    style D fill:#e8f5e8
    style E fill:#fff
```

1. **Draft Generation**: An initial essay is created based on the given topic using a structured prompt.
2. **Reflection**: The draft is critically evaluated by the AI, providing constructive feedback on structure, clarity, arguments, and writing style.
3. **Revision**: The original draft is revised to address all feedback points, resulting in an improved final essay.

## Features

- **Iterative Improvement**: Uses reflection to identify weaknesses and revise accordingly.
- **Structured Prompts**: Ensures consistent, high-quality academic writing.
- **Flexible Models**: Supports both OpenAI and Anthropic models.
- **Configurable**: Easy to modify topics, prompts, and model settings.

## Requirements

- Python 3.8+
- OpenAI API key (for GPT models)
- Anthropic API key (for Claude models)
- Required packages: `openai`, `anthropic`, `python-dotenv`

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/Walid-Ahmed/essay-drafter-with-reflection.git
   cd essay-drafter-with-reflection
   ```

2. Install dependencies:
   ```bash
   pip install openai anthropic python-dotenv
   ```

3. Create a `.env` file with your API keys:
   ```
   OPENAI_API_KEY=your_openai_key_here
   ANTHROPIC_API_KEY=your_anthropic_key_here
   ```

## Usage

1. Configure the topic and settings in `config.py`.

2. Run the main script:
   ```bash
   python run.py
   ```

The script will output the initial draft, reflection feedback, and final revised essay.

## Configuration

- **Topic**: Modify `topic` in `config.py` to change the essay subject.
- **Model**: Change `model` in `config.py` to use different LLMs (e.g., "claude-3-5-sonnet-20241022" for Anthropic).
- **Prompts**: Customize the drafting, reflection, and revision prompts as needed.

## Files

- `run.py`: Main script to execute the essay drafting process.
- `config.py`: Configuration file with prompts and settings.
- `w_utils.py`: Utility functions for calling AI models.
- `utils.py`: Additional utility prompts (alternative configurations).

## Contributing

Feel free to submit issues, feature requests, or pull requests to improve the project.

## License

This project is open-source. Please check the license file for details.