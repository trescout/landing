# Artificial intelligence-supported personalized training

DeepTutor is a lifelong learning-based private tutoring system that offers personalized education processes using student data. The project aims to optimize the learning experience with artificial intelligence-supported individualized tutoring methods.

- ★ 64,233
- Python
- GitHub Trending · 2026-07-16

## Updates

- **November 29, 2026:** Stars 61,163 → 64,233, latest release v1.7.4 (November 20, 2026).
- **November 21, 2026:** Stars 59,553 → 61,163, latest release v1.7.4 (November 20, 2026).
- **November 16, 2026:** Stars 58,993 → 59,553, latest release v1.7.3 (November 15, 2026).
- **November 14, 2026:** Stars 56,036 → 58,993, latest release v1.7.2 (November 6, 2026).

## What you get

- Private lesson system focused on lifelong learning
- Interaction with personalized artificial intelligence agents
- Advanced knowledge base and RAG support

## Installation

**Quick installation**

```
mkdir -p my-deeptutor && cd my-deeptutor
pip install -U deeptutor
deeptutor init     # prompts for ports + LLM provider + optional embedding
deeptutor start    # starts backend + frontend; keep the terminal open
```

**Running with Docker**

```
docker run --rm --name deeptutor \
  -p 127.0.0.1:3782:3782 \
  -v deeptutor-data:/app/data \
  ghcr.io/hkuds/deeptutor:latest
```

## Running it

**System initialization**

```
deeptutor start    # starts backend + frontend; keep the terminal open
```

## If you don't write code

Paste this into your AI agent (Claude Code · Codex · Antigravity)

How can I personalize my learning process using the DeepTutor system? Explain the basic steps I need to follow to create my own AI partners and optimize my lifelong learning experience by integrating my custom training materials into this system.

Repository: https://github.com/HKUDS/DeepTutor. Follow the official instructions in the README of this repository for setup and execution.

Before starting, check which OS we are on and if the necessary tools (e.g., Python, Node.js, Git, Docker) are installed. Install any missing ones step-by-step according to this system.

Create a new, empty folder to work in. Do not touch any files outside this folder and do not delete anything. Tell me what you are going to do in one sentence before running each command.

Tell me what I should see on the screen at the end of each step. If an error occurs, I will paste the error message to you exactly as it is, and we will fix it together.

## Related dictionary terms

- [Lifelong Learning](https://trescout.com/en/dictionary/lifelong-learning/)
- [Personalized Tutoring](https://trescout.com/en/dictionary/personalized-tutoring/)
- [Tutoring](https://trescout.com/en/dictionary/tutoring/)
- [RAG](https://trescout.com/en/dictionary/rag/)
- [Artificial Intelligence](https://trescout.com/en/dictionary/artificial-intelligence/)

- **Who it is for:** It is suitable for students and instructors who want to create their own private educational assistant and establish a personalized learning environment.
- **License:** Apache-2.0

## Links

- [GitHub repository →](https://github.com/HKUDS/DeepTutor)
- [Read in Turkish →](https://trescout.com/discover/deeptutor/)

TreScout did not build this tool · we found it in GitHub trends and wrote it up. This page describes the repository as of 2026-07-16: The star count and our text belong to that day, the repository may have changed since. Check the repository link for the current state. The introductory text was prepared with AI from the repository's own documentation, and this page was **machine-translated** from the Turkish original · the Turkish version prevails.

---
Source: TreScout Discover · https://trescout.com/en/discover/deeptutor/
