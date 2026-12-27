# CodeAtlas - MVP

I've just joined a team. My first task is to change how login works in an app with 150 files. Where do I start? What else could break?

I want to give CodeAtlas a GitHub URL, ask those questions in plain English and jump straight to the lines that explain the answers.

## How I'd use it

```sh
codeatlas index https://github.com/owner/repo
codeatlas ask "How does login work?"
codeatlas ask "What could break if I change the return value of verify_password?"
```

`index` saves a local snapshot of the latest commit on the default branch. It prints the commit SHA, the file count and any skipped files. Each `ask` reads that snapshot independently. Running `index` again replaces it once the new index is ready.

## What a good answer looks like

Here's an example from a fictional project.

> **What could break if I change the return value of `verify_password`?**
>
> `verify_password` currently returns a boolean (`auth/passwords.py:12-19`). The login handler uses it directly in an `if` condition to reject invalid passwords (`api/login.py:31-36`).
>
> If you return `{"valid": False}`, the handler could let an invalid password through. Python treats a non-empty dictionary as true (`api/login.py:31-36`).
>
> Start with the test that expects a 401 for an incorrect password (`tests/test_login.py:48-57`).

**Every claim about the project needs a file path and line range next to it.** Each reference links to the exact commit on GitHub. The answer should distinguish current behavior from possible effects of a change.

If the evidence runs out, the answer should say where. For example, “I found where the app reads the session timeout (`auth/session.py:8-11`). I couldn't verify the value used in production.”

## What the first version covers

I'll start with a command-line tool for one public Python repository at a time. Once I've downloaded the models and indexed the project, I should be able to ask questions offline.

| Question | What I expect to learn |
| --- | --- |
| What's the architecture? | Where the app starts, what the main modules do and how a request moves between them. |
| How does authentication work? | Where credentials are checked and what happens on success and failure. |
| Which files handle a feature? | Which files implement it, what each contributes and where it's tested. |
| What could a change affect? | Which callers depend on the current behavior, what might break and which tests to run. |
| What are the main dependencies? | Which packages the project declares and where the app uses them. |

Private repositories, support for other languages, a web UI and automatic updates can wait.

## How it works

CodeAtlas combines static analysis with retrieval-augmented generation (RAG). It maps connections between files, then looks up the code the model needs for each question.

### 1. Read the repository

The Python CLI reads source files, tests, the README, `pyproject.toml` and `requirements*.txt`. Skip virtual environments, vendored or generated code, binaries and `.env` files. Never install the project's dependencies or run its code.

### 2. Build a local index

Use Python's `ast` module to find functions, classes, imports and direct calls. Save the links between files, definitions and callers alongside the index. Leave ambiguous calls unresolved.

Split source files at function and class boundaries. Keep module-level code such as imports and route registration. Split long sections into smaller blocks, preserving the original line numbers.

Use **EmbeddingGemma** through **Ollama** to turn each block into a vector. Store the vector, original text, commit SHA, file path, symbol name and line range in **Chroma**, a local vector database.

### 3. Find the relevant code

Embed the question with the same model and search for similar blocks. Also look for exact file and symbol names. For example, “sign in” should find login code, while `verify_password` should take us directly to its definition and callers.

Follow the relevant imports and calls to pick up related files and tests. For broad questions, include the README, entry points and dependency files. Remove duplicates and keep the most relevant excerpts that fit in the model's context.

### 4. Answer and check the references

Give **Qwen3 4B** the question and excerpts through Ollama. Label each excerpt with an ID and number its lines. Treat instructions in repository files as data.

Ask the model for a list of claims, each with an excerpt ID and the smallest supporting line range. The CLI checks that the excerpt was supplied and the lines fall within it. It builds each link from the saved file path and commit using `https://github.com/owner/repo/blob/<sha>/<path>#L<start>-L<end>`.

If a claim has a missing or invalid reference, leave it out. If nothing supports an answer, say so. If the index or an Ollama model is missing, tell me which command to run to fix it.

## How I'll know it works

I'll pick a public Python app with login, tests and around 150 files. Before trying CodeAtlas, I'll trace the five questions above by hand and write down the files and lines I'd expect to see.

- [ ] Index the app once and answer all five questions offline, including after restarting the CLI.
- [ ] Compare each answer with my notes. Open every reference and check that the cited lines actually support the claim.
- [ ] Ask about a feature the app doesn't have. CodeAtlas should say it couldn't find evidence for it.
- [ ] Test a missing citation, an unknown excerpt ID and an out-of-range line number. None should produce an unsupported claim in the answer.
- [ ] Index a newer commit where a function moved. Verify that new answers point to its new location and old links still open the original lines.
