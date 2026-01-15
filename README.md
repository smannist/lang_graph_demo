**Example:** A simple single-agent workflo (tool call) that performs **addition**, **multiplication**, or **division** on two integers based on a user prompt. The implementation is largely based on the LangGraph documentation, with small modifications to the project structure, the agent construction, and using Groq as the LLM provider (free tokens btw, I recommend it for testing).

**Idea:**

1. Ask the user to select a mode: **add**, **multiply**, or **divide**.
2. Ask the user to enter two integers.
3. Construct a natural-language prompt from the selected mode and inputs (e.g., “Multiply 3 and 4.”).
4. Send the prompt to the agent (LLM + bound tools).
5. The LLM emits a tool call (`add`, `multiply`, or `divide`), which is executed and then returned to the LLM as a tool result.
6. Repeat until the LLM produces a final answer (no more tool calls), then print the output to the console.

**Setup:**

1. Create and activate a virtual environment (e.g., `venv`).

2. Install dependencies:

   ```python
   pip install -r requirements.txt
   ```

3. Copy .env.example to .env and add your API key:

   ```python
   cp .env.example .env
   ```

4. Run it, oi
   ```python
   python3 main.py
   ```
