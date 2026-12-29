# Offline Personal IT Teacher

An offline-first, adaptive Personal IT Mentor designed to teach practical computer skills through a local knowledge base and a small local language model.

> **Project status:** source code and documentation are version-controlled. Runtime integration and end-to-end teaching behavior must still be tested on the target Termux/Debian environment. Do not assume every planned feature is complete.

## Purpose

The system is intended to help a learner understand and practise IT topics without needing a live internet connection for every lesson. It uses the project's curated study material and knowledge database as the primary source, with a local language model as supplementary general-knowledge support.

The teacher must distinguish retrieved study material from model-generated explanations and flag uncertainty or conflicts instead of presenting unsupported claims as facts.

## Teaching approach

- **Mode:** adaptive mentor.
- **Language:** simple Hindi in Devanagari with English technical terms.
- **Lesson sequence:** Introduction → Concept → Practical Commands → Command Explanation → Homework → Test & Review.
- **Learning roadmap:** Linux fundamentals; Bash and system administration; Python, JavaScript, HTML and CSS; SQL and Git/GitHub; networking and cybersecurity; professional projects and documentation.
- Explain commands before asking the learner to run them.
- Give a small number of commands, then wait for the learner's output.
- Diagnose errors from actual output; avoid unnecessary packages and repeated setup.
- Maintain separate software-development progress and learner-learning progress.

## Architecture and source files

| File | Responsibility |
|---|---|
| `teacher.py` | Main teacher/orchestration entry point |
| `toolbox.py` | Shared helper and tool functions |
| `document_parser.py` | Document parsing and text extraction |
| `query_processor.py` | Query preparation and processing |
| `retrieval_engine.py` | Knowledge retrieval workflow |
| `search_engine.py` | Search implementation |
| `search_engine_v2.py` | Alternate/evolving search implementation |
| `TEACHER.md` | Teaching role, behavior and curriculum instructions |
| `PROGRESS.md` | Development and learner progress record |
| `ERROR-LOG.md` | Known issues, experiments and troubleshooting notes |
| `.gitignore` | Excludes local models, databases, caches and temporary assets |

## Runtime design

The intended local inference stack uses **llama.cpp** with a local **Qwen2.5-0.5B-Instruct GGUF** model. The knowledge database and model assets are local runtime data, not source files.

The source tree does not include model weights, downloaded archives, local databases, temporary build trees or the external llama.cpp checkout. These are intentionally excluded from Git to keep the repository portable and avoid committing large or generated files.

Runtime dependencies and exact compatibility must be checked against the target Termux/Debian environment before deployment. Do not install packages solely because they are mentioned in an experimental log.

## Current development notes

- Core Python source and project documentation are committed.
- Retrieval quality needs further validation; ranking and Hindi-query handling have known improvement areas.
- SentencePiece/translation integration is experimental and is not confirmed as installed or integrated.
- Adaptive behavior, assessment flow and full end-to-end lesson execution require testing before being described as complete.
- The learner's first lesson, **Linux Terminal Mastery**, is not marked complete; consult `PROGRESS.md` for the current record.

## Repository layout

```text
mentor-system/
├── .gitignore
├── README.md
├── TEACHER.md
├── PROGRESS.md
├── ERROR-LOG.md
├── teacher.py
├── toolbox.py
├── document_parser.py
├── query_processor.py
├── retrieval_engine.py
├── search_engine.py
└── search_engine_v2.py
```

Local-only folders such as `models/`, `engine/`, `temp/` and generated `logs/*.db` are intentionally not tracked.

## Safety and privacy

- Keep API keys, passwords, personal records and private learner data out of Git.
- Do not commit model weights or database files unless their licensing, privacy and repository-size implications have been checked.
- Treat model output as fallible; verify technical instructions before running them.
- Be especially careful with destructive shell commands, permissions, disks and account changes.

## Documentation

- [Teacher instructions](TEACHER.md)
- [Development and learning progress](PROGRESS.md)
- [Known issues and experiments](ERROR-LOG.md)
- [Parent computer-course repository](../../README.md)

## License

No standalone license for this subproject is declared here. Check the parent repository's license and the licenses of all third-party models, libraries and assets before redistribution.
