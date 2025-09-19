stage1_analyzer/
├── .env                  # Stores API keys and other secrets
├── .gitignore            # Specifies files for Git to ignore
├── Dockerfile            # Instructions to build our application container
├── docker-compose.yml    # Orchestrates the running of our container
├── requirements.txt      # Lists Python dependencies
├── app/                  # Main application source code
│   ├── __init__.py
│   ├── main.py           # FastAPI endpoint definitions
│   ├── models.py         # Pydantic data models
│   └── scanner.py        # Logic for running SCA & SAST tools
├── reports/              # To store the output JSON reports
├── test_repos/           # A place to clone repositories for scanning
└── .vscode/
    └── launch.json       # VS Code debugger configuration