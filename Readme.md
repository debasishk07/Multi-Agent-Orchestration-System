What are the tools used:
1. Flask
    - Web server framework.
    - Handles prompt route to receive user input and return streaming responses.
2. Flask-CORS (Cross Origin Request)
    - Enables cross-origin requests(frontend - backend).
3. LangGraph Supervisor (langGraph_supervisor)
    - Orchestration layer for supervising multiple agents.
    - Routes user input to the most relevant specialized agent.
4. LLM Model(get_llm)
    - Base language model(likely OpenAI/GPT or another LLM backend).
    - Acts as the reasoning engine behind all agents and the supervisor.
5. Specialized Agents(created via create_*_agent)
    - Math Agent -> Calculations, numerical problems.
    - Poem Agent -> Creative writing, poems.
    - Weather Agent -> Fetches weather info.
    - Lunch Vehicle Agent -> Space/rocket event lookups.
    - To-Do list Agent -> Task Mangement (add/edit/delete/read task from TodoList API).
6. Streaming Response (Server-Sent Events)
    - Response(generate_stream(prompt), mimetype="text/event-stream").
    - Allows the frontend to get real-time incremental responses instead of waiting for the full output.