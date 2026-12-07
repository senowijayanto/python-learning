# python-learning

Catatan dan latihan belajar Python step by step, dari latar belakang Go/Node.js menuju AI Engineer
(FastAPI, Pydantic, asyncio, LangGraph, RAG).

## Setup

Membutuhkan [uv](https://docs.astral.sh/uv/).

```bash
uv sync                  # membuat .venv dan memasang dependency dari uv.lock
uv run l01_env.py        # menjalankan file latihan
uv run python            # membuka REPL di dalam .venv
```

## Daftar pelajaran

| # | Topik | File | Status |
|---|-------|------|--------|
| 1 | Menjalankan Python: REPL, file .py, uv, virtual environment | `l01_env.py` | ✅ |
| 2 | Variabel, tipe dasar, indentasi | `l02_types.py` | ⏳ |
| 3 | list, dict, set (vs slice, map di Go) | | |
| 4 | if, for, range, enumerate, zip, comprehension | | |
| 5 | Fungsi dan type hints | | |
| 6 | Error handling (try/except) dan membaca traceback | | |
| 7 | LeetCode pertama: Two Sum | | |
| 8 | Generator, context manager, decorator, dataclass, pytest, asyncio | | |
