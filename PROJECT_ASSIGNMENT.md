# AI Agent Development Project

## Overview

In this project, you will design and implement an **AI Agent** that receives output from a Large Language Model (LLM) and performs concrete actions based on that output. The agent should be able to interpret LLM responses and execute various tasks across different domains and applications.

## Learning Objectives

By completing this project, you will:
- Understand how to integrate LLM APIs into practical applications
- Design and implement a system that interprets natural language outputs and converts them into executable actions
- Work with various external programs, APIs, and system operations
- Build a flexible, extensible agent architecture
- Practice error handling and user interaction design

## Project Requirements

### Core Components

Your AI agent must include:

1. **LLM Integration Module**
   - Connect to an LLM API (OpenAI, Anthropic, Google, or others)
   - Send prompts and receive responses
   - Handle API errors and rate limiting

2. **Action Interpreter/Executor**
   - Parse LLM output to extract actionable commands
   - Convert LLM responses into executable operations
   - Execute actions across different domains (e.g., file operations, system commands, API calls, database operations)

3. **Domain-Specific Modules** (at least 2 different types)
   - Choose from different application domains:
     - File system operations (create, move, rename files/folders)
     - System commands (running scripts, executing commands)
     - Database operations (CRUD operations)
     - Web API interactions (REST API calls)
     - Email/SMS notifications
     - Calendar/event management
     - Data processing (CSV, JSON, etc.)
     - Image/document processing
     - Code execution (running Python scripts, etc.)
     - Or any other domain you find interesting!

4. **User Interface**
   - Terminal-based or GUI interface
   - Allow users to input natural language requests
   - Display results and execution status
   - Provide feedback on actions taken

5. **Error Handling & Safety**
   - Validate LLM outputs before execution
   - Handle errors gracefully
   - Implement safety checks (e.g., confirmation for destructive operations)
   - Log all actions for auditability

### Technical Specifications

1. **Language & Framework**
   - Primary language: Python 3.8+
   - Use appropriate libraries for LLM integration
   - Implement proper dependency management (requirements.txt)

2. **Code Organization**
   - Modular design with clear separation of concerns
   - Well-documented code with docstrings
   - Follow PEP 8 style guidelines

3. **LLM Output Format**
   - Define a structured format for LLM responses (JSON, DSL, or structured text)
   - The agent should parse this format to extract commands
   - Consider using prompt engineering to ensure consistent output format

## Project Structure

Your project should include:

```
your_agent_project/
├── README.md                    # Project documentation
├── requirements.txt             # Python dependencies
├── .env.example                  # Example environment variables
├── .gitignore                   # Git ignore file
├── agent.py                     # Main agent entry point
├── llm_integration.py           # LLM API integration
├── action_executor.py            # Action execution engine
├── domains/                      # Domain-specific modules
│   ├── file_operations.py
│   ├── system_commands.py
│   ├── database_ops.py
│   └── ...
├── utils/                        # Utility functions
│   ├── parser.py                 # LLM output parser
│   ├── logger.py                 # Logging utilities
│   └── validator.py              # Action validation
└── tests/                        # Unit tests (optional but recommended)
    └── test_agent.py
```

## Example Use Cases

### Example 1: File Organization Agent
- **User Request**: "Organize all PDF files in my Downloads folder into a Documents folder"
- **LLM Output**: Generates structured commands (e.g., DSL code)
- **Agent Action**: Executes file operations to move PDFs to Documents folder

### Example 2: System Automation Agent
- **User Request**: "Run a backup of my project files and email me when it's done"
- **LLM Output**: Generates commands for file backup and email notification
- **Agent Action**: Creates backup, sends email notification

### Example 3: Data Processing Agent
- **User Request**: "Analyze the sales data CSV and create a summary report"
- **LLM Output**: Generates data processing commands
- **Agent Action**: Reads CSV, processes data, generates report

### Example 4: Multi-Domain Agent
- **User Request**: "Find all invoices from last month, extract totals, and update the database"
- **LLM Output**: Generates commands for file search, data extraction, and database update
- **Agent Action**: Searches files, extracts data, updates database

## Deliverables

### 1. Source Code (70%)
- Complete, working implementation
- Well-organized and documented code
- At least 2 different domain modules
- Error handling and validation
- User interface (terminal or GUI)

### 2. Documentation (20%)
- **README.md** with:
  - Project overview and architecture
  - Installation instructions
  - Usage examples
  - API documentation (if applicable)
  - Known limitations and future improvements

### 3. Demonstration (10%)
- Working demo of your agent
- Show at least 3 different use cases
- Demonstrate error handling

## Submission Requirements

1. **Code Repository**
   - Push to GitHub/GitLab (private repository is fine)
   - Include all source files
   - Include requirements.txt and README.md

2. **Report/Documentation**
   - Architecture diagram (optional but recommended)
   - Design decisions and trade-offs
   - Challenges faced and solutions

3. **Demo Video** (Optional)
   - 3-5 minute video showing your agent in action
   - Explain key features and use cases

## Grading Rubric

| Criteria | Points | Description |
|----------|--------|-------------|
| **Functionality** | 30 | Agent works correctly, handles errors, executes actions properly |
| **LLM Integration** | 15 | Proper API integration, output parsing, error handling |
| **Domain Modules** | 20 | At least 2 different domains implemented well |
| **Code Quality** | 15 | Clean, organized, documented, follows best practices |
| **User Interface** | 10 | Intuitive, user-friendly interface |
| **Documentation** | 10 | Clear README, code comments, usage examples |

## Getting Started

### Step 1: Choose Your Domains
Think about what types of actions would be useful. Some ideas:
- File management and organization
- Data processing and analysis
- System automation
- Web scraping and API interactions
- Database operations
- Email/communication automation
- Content generation and processing

### Step 2: Design Your Architecture
- How will LLM output be structured?
- How will you parse and validate LLM responses?
- What actions will your agent support?
- How will you ensure safety and error handling?

### Step 3: Implement Core Components
1. Set up LLM API integration
2. Build the action executor
3. Implement domain-specific modules
4. Create user interface
5. Add error handling and logging

### Step 4: Test and Refine
- Test with various LLM outputs
- Handle edge cases and errors
- Improve user experience
- Document everything

## Example Reference Implementation

A reference implementation is provided in this repository:
- `file_manager.py` - File operation functions
- `dsl_executor.py` - DSL language executor
- `file_organizer.py` - AI agent that uses LLM to organize files

**Note:** Your implementation should be different and demonstrate your own creativity and problem-solving approach.

## Tips for Success

1. **Start Simple**: Begin with one domain and one action type, then expand
2. **Structured Output**: Use prompt engineering to get structured LLM output (JSON, YAML, or custom DSL)
3. **Safety First**: Always validate LLM outputs before execution
4. **Modular Design**: Make it easy to add new domains and actions
5. **User Feedback**: Show what the agent is doing and why
6. **Error Recovery**: Handle failures gracefully and provide helpful error messages

## Resources

- [OpenAI API Documentation](https://platform.openai.com/docs)
- [Anthropic API Documentation](https://docs.anthropic.com/)
- [Google AI API Documentation](https://ai.google.dev/docs)
- Python subprocess module for system commands
- Python libraries for your chosen domains (e.g., `pandas`, `requests`, `sqlalchemy`)

## Questions?

If you have questions about the project requirements, please ask early. We're here to help!

## Deadline

**Due Date:** [To be announced by instructor]

**Late Policy:** [To be announced by instructor]

---

**Good luck and have fun building your AI agent!** 🚀

