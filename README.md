# FastAPI Project Blueprint

This is a modular FastAPI application that provides basic routes for user authentication (Login and Register) and a home page. It includes custom logging middleware to track requests and responses.

## Project Structure

- **`app.py`**: The main entry point of the application. It initializes the FastAPI instance, configures CORS (Cross-Origin Resource Sharing), adds logging middleware, and includes all sub-routers.
- **`Home/home.py`**: Contains the route for the home page (`/`).
- **`Login/login.py`**: Contains the authentication routes for user login (GET and POST `/login`).
- **`Register/register.py`**: Contains the route for user registration (`/register`).
- **`Logs/logger.py`**: Implements a custom `LoggingMiddleware` using `starlette.middleware.base`. It logs the request method, URL, client IP, response status code, and processing time.
- **`Logs/log.csv`**: The storage file for the application logs, formatted for easy analysis.
- **`.env`**: A configuration file for environment variables (currently empty).
- **`requirements.txt`**: Lists the Python dependencies required to run the project.

## Installation

To set up the project on your local machine, follow these steps:

1. **Clone the repository** (if applicable) or navigate to the project directory.
2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv venv
   ```
3. **Activate the virtual environment**:
   - On Windows:
     ```bash
     venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```bash
     source venv/bin/activate
     ```
4. **Install the dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Execution

You can start the FastAPI server in two ways:

### 1. Running via Python Script
The `app.py` file includes a block to run the server directly using `uvicorn`. Execute the following command:
```bash
python app.py
```
The server will start at `http://localhost:3001` with auto-reload enabled.

### 2. Running via Uvicorn CLI
Alternatively, you can run the application directly with `uvicorn`:
```bash
uvicorn app:app --host localhost --port 3001 --reload
```

Once the server is running, you can access the interactive API documentation at:
- Swagger UI: [http://localhost:3001/docs](http://localhost:3001/docs)
- Redoc: [http://localhost:3001/redoc](http://localhost:3001/redoc)
