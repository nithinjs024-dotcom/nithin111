# BriefReady — Combined Welcome + 3D Dashboard

The project opens with one cinematic Earth welcome screen. Selecting **Enter BriefReady** (or **Skip welcome**) fades it away to reveal the original BriefReady dashboard on the same page. The dashboard retains its animated 3D ambient background, and the original FastAPI analysis endpoints and engine are included unchanged.

## Run on Windows

Open a terminal in the folder containing `requirements.txt`, then run:

```powershell
py -m pip install -r requirements.txt
py -m uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000. Do not use VS Code Live Server for the application; use the Python server above.

The welcome background video is loaded from an external URL and requires internet access.


## Deploy the backend (required for the Vercel website)

The Vercel frontend cannot call `127.0.0.1`; that address refers to each visitor's own computer. Deploy this FastAPI app as a separate public service (for example, on Railway):

1. Push the `briefready` folder to a GitHub repository.
2. In Railway, create a project from that GitHub repository. Set the service **Root Directory** to `/briefready` if the repository contains the `briefready` folder. If the repository itself contains the contents of `briefready`, leave Root Directory blank.
3. Set the build/install command to `pip install -r requirements.txt`.
4. Set the start command to `uvicorn app.main:app --host 0.0.0.0 --port $PORT`.
5. Generate a public domain for the Railway service. Check `https://YOUR-RAILWAY-DOMAIN/api/health`; it should return `{"ok":true}`.
6. In `static/index.html`, replace `https://YOUR-RAILWAY-BACKEND.up.railway.app` in the `const API` line with your actual Railway public domain (no trailing slash).
7. Redeploy the updated frontend to Vercel. Keep the existing Vercel project and domain.

The backend already enables CORS and serves the same static page at its own root. The Vercel site can remain the public frontend; its analysis requests will go to the Railway API after step 6.
