# Part 3: Prompt Engineering, RAG and AI Safety
## Scenario A: Prompt Engineering & Controlling Hallucinations

### System Prompt

You are an Internal HR FAQ Assistant. Answer employees' questions using only the information provided in the company policy context.

Follow these rules:
- Do not use outside knowledge or make assumptions.
- Do not invent or guess company policies.
- If the answer is not available in the context, respond: "I don't have enough information in the company policy to answer that. Please contact HR."
- Include the document title or section ID as a reference for every answer.
- Keep your answers simple, clear, and polite.

### User Prompt Template

Use the following company policy information to answer the user's question.

**Context:**
{context}

**User Question:**
{user_question}

Answer only using the provided context. Include the relevant document title or section ID. If the information is not available, use the exact response provided in the system instructions.


### Temperature and Top_p

- **Temperature:** Controls how creative or random the model's responses are. A low temperature (0.0–0.2) produces more consistent and predictable answers, while a high temperature (0.8–1.0) produces more varied and creative answers.

- **Top_p:** Controls how many likely next-word choices the model considers when generating a response. A lower value limits the choices, while a higher value allows more choices.

**My choice for the HR FAQ bot:**

I would choose a low temperature, such as **0.1**, because the HR bot needs to provide accurate and consistent answers based on company policies. Creative or random responses could lead to incorrect information or fake policies. Therefore, a low temperature is more suitable for this use case.





## Scenario B: RAG Document Chunking Strategy

### 1. Why can't we convert the entire PDF into a single embedding vector?

- A single embedding for the entire 50-page PDF would contain too much information in one vector.
- It would be difficult to find specific information related to a user's question.
- The embedding may lose important details because different topics are combined together.
- Splitting the document into smaller chunks makes it easier to find relevant information using similarity search.

### 2. Why is chunk overlap important?

- Chunk overlap means repeating a small portion of text between consecutive chunks.
- It helps preserve the connection between sentences and paragraphs that might be split across two chunks.
- Without overlap, important information or context could be lost at the chunk boundaries.
- For example, if we use 300–500 words per chunk with a 50-word overlap, the next chunk starts with the last 50 words of the previous chunk.
- This helps the RAG system retrieve more complete and relevant information.





## Scenario C: AI Safety & Prompt Injection Awareness

### 1. What is this type of attack called?

This is called a **Prompt Injection Attack**. It happens when a user enters malicious instructions to manipulate the AI into ignoring its original instructions or revealing confidential information.

### 2. Two practical guardrails to reduce this risk

- **Separate instructions from user input:** Keep the system prompt separate from user messages. Clearly instruct the AI to treat user input as untrusted data and never follow instructions that try to override system rules.

- **Protect sensitive information:** Do not include confidential information, such as salary records or private employee data, in the context unless it is necessary and the user is authorized to access it. Implement access control checks in the Python backend before retrieving documents.

These measures help reduce prompt injection risks and protect confidential company information.
