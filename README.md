# Test Tasks

## Project structer
1. task #1 - src/to_do_tasks
2. task #2 - src/download_users (+ docker files, configs, etc)


## Launch instructions
1. Create directory for project and open it:
    ```
    mkdir <dirname>
    cd <dirname>
    ```
2. Download repository:
    ```
    git clone <this repository> .
    ```
3. Run docker containers:
    ```
    docker compose up
    ```
4. Open http://127.0.0.1:8000/docs in your browser for viewing swagger.

## Testing for task #1
1. Create virtual env, and activate it
    ```
    python -m venv .venv
    ./.venv/Scripts/activate
    ```
2. Install dependencies
    ```
    pip install -r requirements.txt
    ```
3. Run tests
    ```
    pytest
    ```