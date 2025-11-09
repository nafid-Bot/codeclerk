# CodeClerk Backend

## Getting Started

1. Open terminal inside the `codeclerk-backend` directory
2. Create and activate a virtual environment:

   ```bash
   python -m venv venv
   ```

   Activate env using command.

   - Windows:

   ```bash
   .\venv\Scripts\activate
   ```

   - MacOS/Linux:

   ```bash
   source venv/bin/activate
   ```

3. Run `pip install -r requirements.txt` to install the dependencies
4. Copy the contents of **env.explained** to a new file called **.env** and fill in the values
5. Run `uvicorn api:app --reload` to start the development server. The backend will be running on http://localhost:8000/
