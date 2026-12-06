# DEVFORGE

> **Building Skills. Forging Solutions.**

A beginner-friendly **Python Fundamentals** learning guide and hands-on project collection designed to take you from absolute zero to building real-world Python and AI applications.

---

## Repository Structure

```text
DEVFORGE/
├── guide/                                      # Step-by-step beginner guides (11 topics)
├── fundamentals/                               # Runnable, clean Python examples (11 topics)
├── projects/
│   ├── project_01_expense_tracker/             # Python + JSON file storage
│   ├── project_02_web_scraper/                 # requests + BeautifulSoup
│   ├── project_03_rest_api/                    # FastAPI + Pydantic
│   ├── project_04_ai_doc_assistant/            # LLM APIs + RAG (with Offline Demo Mode)
│   └── project_05_ai_automation_system/        # Tool Calling + Agents (with Offline Demo Mode)
├── requirements.txt
└── README.md
```

---

## Part 1: Python Fundamentals Roadmap (11 Topics)

Each topic includes a **beginner-friendly guide** (simple English, real-world examples, line-by-line explanations, expected output, and a practice exercise) paired with a **runnable `.py` script**.

| # | Topic | Learning Guide | Runnable Code |
|---|-------|---------------|---------------|
| 01 | Variables and Data Types | [Guide 01](guide/01_variables_and_data_types.md) | [01_variables_and_data_types.py](fundamentals/01_variables_and_data_types.py) |
| 02 | Strings and Numbers | [Guide 02](guide/02_strings_and_numbers.md) | [02_strings_and_numbers.py](fundamentals/02_strings_and_numbers.py) |
| 03 | Lists, Tuples, Sets & Dictionaries | [Guide 03](guide/03_lists_tuples_sets_dicts.md) | [03_lists_tuples_sets_dicts.py](fundamentals/03_lists_tuples_sets_dicts.py) |
| 04 | Conditions (`if` / `elif` / `else`) | [Guide 04](guide/04_conditions.md) | [04_conditions.py](fundamentals/04_conditions.py) |
| 05 | Loops (`for` & `while`) | [Guide 05](guide/05_loops.md) | [05_loops.py](fundamentals/05_loops.py) |
| 06 | Functions | [Guide 06](guide/06_functions.md) | [06_functions.py](fundamentals/06_functions.py) |
| 07 | Exception Handling | [Guide 07](guide/07_exception_handling.md) | [07_exception_handling.py](fundamentals/07_exception_handling.py) |
| 08 | File Handling | [Guide 08](guide/08_file_handling.md) | [08_file_handling.py](fundamentals/08_file_handling.py) |
| 09 | Modules and Packages | [Guide 09](guide/09_modules_and_packages.md) | [09_modules_and_packages.py](fundamentals/09_modules_and_packages.py) |
| 10 | Object-Oriented Programming (OOP) | [Guide 10](guide/10_object_oriented_programming.md) | [10_object_oriented_programming.py](fundamentals/10_object_oriented_programming.py) |
| 11 | Basic Data Structures & Algorithms | [Guide 11](guide/11_basic_data_structures_and_algorithms.md) | [11_basic_dsa.py](fundamentals/11_basic_dsa.py) |

---

## Part 2: 5 Recommended Projects

| # | Project | Tech Stack | Entry File |
|---|---------|-----------|------------|
| 01 | Expense Tracker | Python · Files (`json`) | [expense_tracker.py](projects/project_01_expense_tracker/expense_tracker.py) |
| 02 | Web Scraper | `requests` · `BeautifulSoup` | [web_scraper.py](projects/project_02_web_scraper/web_scraper.py) |
| 03 | REST API | `FastAPI` · `Pydantic` | [rest_api.py](projects/project_03_rest_api/rest_api.py) |
| 04 | AI-Powered Document Assistant | LLM APIs · RAG | [doc_assistant.py](projects/project_04_ai_doc_assistant/doc_assistant.py) |
| 05 | AI Automation System | Tool Calling · Agents | [ai_automation.py](projects/project_05_ai_automation_system/ai_automation.py) |

---

## Quick Start

1. **Run any Fundamentals script** (zero extra packages needed):
   ```bash
   python fundamentals/01_variables_and_data_types.py
   ```
2. **Install optional packages for Projects 02–05**:
   ```bash
   pip install -r requirements.txt
   ```
3. **Run Project 03 (FastAPI)**:
   ```bash
   uvicorn projects.project_03_rest_api.rest_api:app --reload
   ```
   Then open `http://127.0.0.1:8000/docs` in your browser.
