# Campus Survey

A campus visitor can submit feedback, browse responses, edit a survey and delete it. The Vue 3 interface calls a FastAPI service that persists responses in SQLite. This local demo grew out of SWE 642 coursework at George Mason University.

## Run locally

Use Python 3.10+ and Node.js 22. From the repository root, start the API in a virtual environment.

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -r backend/requirements.txt
python -m uvicorn app:app --app-dir backend --port 8080
```

On Windows PowerShell, activate with `.venv\Scripts\Activate.ps1`. In a second terminal, start the frontend.

```sh
cd frontend
npm ci
npm run dev
```

Open http://localhost:4200 and submit a fictional campus visit. Open the survey list, edit a comment, refresh to verify persistence, then delete the entry. The API reference is at http://localhost:8080/docs. The development proxy forwards browser requests to the local API. Anyone with access to the running demo can view and edit its records, so use sample data.

[Original coursework demo](https://drive.google.com/file/d/1RFvPG1xXXfSrFzZqiu8g3N7WPPTrJAl0/view?usp=drive_link)
