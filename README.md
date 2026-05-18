# Title Generator AI Backend

AI-powered backend that analyzes a **folder of photos and videos** and returns **3 suggested album titles** (with optional Gen Z, Gen Alpha, Millennial, or Standard styling).

This guide is written for **Windows** students step by step. Mac/Linux steps are included where they differ.

---

## Table of contents

1. [What you need before starting](#1-what-you-need-before-starting)
2. [Get the project on your computer](#2-get-the-project-on-your-computer)
3. [Open a terminal in the project folder](#3-open-a-terminal-in-the-project-folder)
4. [Create a virtual environment (recommended)](#4-create-a-virtual-environment-recommended)
5. [Install dependencies](#5-install-dependencies)
6. [Start the server](#6-start-the-server)
7. [Check that it is running](#7-check-that-it-is-running)
8. [Analyze a folder of images (main feature)](#8-analyze-a-folder-of-images-main-feature)
9. [Using the browser UI (Swagger)](#9-using-the-browser-ui-swagger)
10. [Supported file types and themes](#10-supported-file-types-and-themes)
11. [Stopping the server](#11-stopping-the-server)
12. [Troubleshooting (Windows)](#12-troubleshooting-windows)
13. [Project structure](#13-project-structure)

---

## 1. What you need before starting

| Requirement | Details |
|-------------|---------|
| **Operating system** | Windows 10 or Windows 11 (this guide). macOS/Linux also work with small command changes below. |
| **Python** | **Python 3.10, 3.11, or 3.12** (64-bit). Do **not** use Python 2. |
| **Internet** | Required the **first time** you run the app (downloads AI model ~500 MB+ from Hugging Face). |
| **Disk space** | At least **3–5 GB free** (Python packages + PyTorch + model cache). |
| **RAM** | **8 GB minimum** recommended; 16 GB is better for faster processing. |

### Install Python on Windows (if you do not have it)

1. Go to [https://www.python.org/downloads/windows/](https://www.python.org/downloads/windows/)
2. Download the latest **Python 3.11** or **3.12** **Windows installer (64-bit)**.
3. Run the installer.
4. **Important:** On the first screen, check **“Add python.exe to PATH”**, then click **Install Now**.
5. Close and reopen **Command Prompt** or **PowerShell** after installation.

### Verify Python is installed

Open **Command Prompt** or **PowerShell** and run:

```cmd
python --version
```

You should see something like `Python 3.11.9`.

If `python` is not found, try:

```cmd
py --version
```

On Windows, use `py` instead of `python` in the rest of this guide if `python` does not work (e.g. `py -m venv venv`).

Also verify **pip**:

```cmd
python -m pip --version
```

---

## 2. Get the project on your computer

### Option A: You received a ZIP folder

1. Extract the ZIP (e.g. to `C:\Users\YourName\Documents\Title Generator INTERNSHIP MVJ PROJECT`).
2. Remember the full path to the folder—it must not be inside a path that needs special permissions only (avoid `C:\Program Files` if possible).

### Option B: Clone with Git

```cmd
cd %USERPROFILE%\Documents
git clone <repository-url>
cd "Title Generator INTERNSHIP MVJ PROJECT"
```

The folder should contain at least:

- `app/` (Python code)
- `requirements.txt`
- `photo/` or `roses/` (sample images for testing)

---

## 3. Open a terminal in the project folder

### Method 1: File Explorer

1. Open the project folder in **File Explorer**.
2. Click the **address bar**, type `cmd`, press **Enter** — a Command Prompt opens in that folder.

### Method 2: Manual `cd`

Replace the path with **your** actual project path:

```cmd
cd /d "C:\Users\YourName\Documents\Title Generator INTERNSHIP MVJ PROJECT"
```

**Note:** Paths with spaces **must** be in double quotes on Windows.

You must run all commands below from this folder (where `requirements.txt` lives).

---

## 4. Create a virtual environment (recommended)

A virtual environment keeps this project’s packages separate from other Python projects.

### Windows (Command Prompt or PowerShell)

```cmd
python -m venv venv
```

Activate it:

**Command Prompt:**

```cmd
venv\Scripts\activate.bat
```

**PowerShell** (if scripts are blocked, see [Troubleshooting](#12-troubleshooting-windows)):

```powershell
venv\Scripts\Activate.ps1
```

When activation works, your prompt shows `(venv)` at the beginning.

### macOS / Linux (for reference)

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## 5. Install dependencies

With `(venv)` active and your terminal in the project root:

```cmd
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

This installs:

- **FastAPI** + **Uvicorn** (web server)
- **PyTorch**, **Transformers**, **BLIP** (image AI)
- **OpenCV**, **Pillow** (images and video frames)

### Expect this to take a while

- Download size is **large** (especially `torch`).
- On a slow connection, allow **15–45+ minutes**.
- Do not close the terminal until it finishes with no red **ERROR** lines.

### If PyTorch fails on Windows

Try installing CPU-only PyTorch first, then the rest:

```cmd
python -m pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu
python -m pip install -r requirements.txt
```

---

## 6. Start the server

Stay in the **project root** (folder containing `app` and `requirements.txt`), with `venv` activated:

```cmd
python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

### What you should see

1. Uvicorn starts and listens on `http://127.0.0.1:8000`
2. On **first request** (or sometimes at import), you may see:  
   `Loading local Vision model (BLIP)...`  
   The model downloads once into your Hugging Face cache (usually under `%USERPROFILE%\.cache\huggingface`).

**Keep this terminal window open** while you use the app. Closing it stops the server.

---

## 7. Check that it is running

Open a **second** terminal (leave the server running in the first).

### Browser

Visit: [http://127.0.0.1:8000/health](http://127.0.0.1:8000/health)

You should see:

```json
{"status":"healthy"}
```

### Command line (Windows 10/11 includes curl)

```cmd
curl http://127.0.0.1:8000/health
```

---

## 8. Analyze a folder of images (main feature)

The API endpoint is:

```http
POST http://127.0.0.1:8000/v1/analyze
```

**Body (JSON):**

| Field | Required | Description |
|-------|----------|-------------|
| `folder_path` | **Yes** | Full path to a folder on **your** PC that contains images/videos |
| `theme` | No | `Standard` (default), `genz`, `gen alpha` / `alpha`, `millennial` |
| `user_id` | No | Optional string |
| `metadata` | No | Optional string |

### Important: `folder_path` on Windows

- Use the **full absolute path**, e.g.  
  `C:\Users\YourName\Documents\Title Generator INTERNSHIP MVJ PROJECT\photo`
- In **JSON**, backslashes must be **doubled** or use **forward slashes**:

**Valid examples inside JSON:**

```json
"C:\\Users\\YourName\\Documents\\Title Generator INTERNSHIP MVJ PROJECT\\photo"
```

```json
"C:/Users/YourName/Documents/Title Generator INTERNSHIP MVJ PROJECT/photo"
```

- Put **only image/video files directly inside** that folder (not in subfolders—the app scans one level).
- The folder must exist before you call the API.

### Example: test with the included `photo` folder

Replace `YourName` with your Windows username.

**curl (Command Prompt or PowerShell):**

```cmd
curl -X POST "http://127.0.0.1:8000/v1/analyze" ^
  -H "Content-Type: application/json" ^
  -d "{\"folder_path\": \"C:/Users/YourName/Documents/Title Generator INTERNSHIP MVJ PROJECT/photo\", \"theme\": \"genz\"}"
```

In **PowerShell**, `curl` is often an alias for `Invoke-WebRequest`. Prefer:

```powershell
curl.exe -X POST "http://127.0.0.1:8000/v1/analyze" `
  -H "Content-Type: application/json" `
  -d '{\"folder_path\": \"C:/Users/YourName/Documents/Title Generator INTERNSHIP MVJ PROJECT/photo\", \"theme\": \"genz\"}'
```

Or use PowerShell natively:

```powershell
$body = @{
    folder_path = "C:/Users/YourName/Documents/Title Generator INTERNSHIP MVJ PROJECT/photo"
    theme       = "genz"
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://127.0.0.1:8000/v1/analyze" -Method Post -Body $body -ContentType "application/json"
```

### Example successful response

```json
{
  "request_id": "a1b2c3d4-....",
  "titles": [
    { "text": "pov: lost in the mountain bike", "confidence": 0.95 },
    { "text": "romanticizing the mountain bike", "confidence": 0.9 },
    { "text": "the mountain bike era", "confidence": 0.85 }
  ],
  "summary": "Analyzed 2 files. AI detected: a person riding a bike, ..."
}
```

The **first** analyze call can take **several minutes** while BLIP loads and runs on CPU.

---

## 9. Using the browser UI (Swagger)

Easiest way for demos—no curl needed:

1. Start the server (step 6).
2. Open [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
3. Expand **POST /v1/analyze**
4. Click **Try it out**
5. Edit the JSON body, for example:

```json
{
  "folder_path": "C:/Users/YourName/Documents/Title Generator INTERNSHIP MVJ PROJECT/photo",
  "theme": "millennial"
}
```

6. Click **Execute** and read the response below.

---

## 10. Supported file types and themes

### Supported extensions (files in the folder)

| Images | Videos |
|--------|--------|
| `.png`, `.jpg`, `.jpeg`, `.webp` | `.mp4`, `.mov`, `.avi`, `.mkv` |

**Not supported by the API scanner:** `.avif`, `.gif`, `.heic`, etc. Convert those to `.jpg` or `.png` first.

Hidden files (names starting with `.`) are ignored.

### Theme values (`theme` field)

| Value (examples) | Style |
|------------------|--------|
| `Standard` or omitted | Poetic / classic titles |
| `genz` or `gen z` | Gen Z style (e.g. “pov: …”) |
| `alpha` or `gen alpha` | Gen Alpha style |
| `millennial` | Millennial style |

---

## 11. Stopping the server

In the terminal where Uvicorn is running, press:

**`Ctrl + C`**

To leave the virtual environment:

```cmd
deactivate
```

---

## 12. Troubleshooting (Windows)

### `python` is not recognized

- Reinstall Python with **Add to PATH** checked, or use `py` instead of `python`.

### `ModuleNotFoundError: No module named 'app'`

- You are not in the **project root**. `cd` to the folder that contains the `app` directory.
- Start the server with: `python -m uvicorn app.main:app --reload`

### `Cannot find folder at: ...` (HTTP 400)

- Typo in `folder_path`.
- Use **absolute** path, not relative.
- In JSON, escape backslashes: `\\` or use `/`.
- Folder must exist and be spelled exactly (Windows paths are not case-sensitive but names must match).

### `No images or videos found in that folder` (HTTP 400)

- Folder is empty or only has unsupported extensions (e.g. `.avif`).
- Files must be **directly** in that folder, not only in subfolders.

### PowerShell: “running scripts is disabled” when activating venv

Run once (as your user):

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

Or use **Command Prompt** and `venv\Scripts\activate.bat` instead.

### `pip install` fails or times out

```cmd
python -m pip install --upgrade pip
python -m pip install -r requirements.txt --timeout 120
```

Use a stable network; avoid mobile hotspot if downloads keep failing.

### Server starts but analyze is very slow

- Normal on **CPU-only** Windows laptops; BLIP runs locally.
- Fewer/smaller images = faster test.
- First run is slower (model download + load).

### Firewall / antivirus

- Allow **Python** on private networks if Windows Firewall blocks port 8000.
- Corporate/school networks may block Hugging Face downloads—try home Wi‑Fi for first setup.

### Port 8000 already in use

Use another port:

```cmd
python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8001
```

Then use `http://127.0.0.1:8001` in browser and API calls.

### Hugging Face / SSL errors

- Ensure system date/time is correct.
- Try again on a different network.
- Set environment variable only if your school proxy requires it (ask IT):  
  `set HF_ENDPOINT=https://huggingface.co`

---

## 13. Project structure

```
Title Generator INTERNSHIP MVJ PROJECT/
├── app/
│   ├── main.py                 # FastAPI app entry point
│   ├── api/routes.py           # POST /v1/analyze
│   ├── models/response_models.py
│   └── services/
│       ├── media_processor.py  # BLIP + video frames
│       └── title_generator.py  # Title templates
├── photo/                      # Sample images for testing
├── roses/                      # More sample images
├── requirements.txt            # Python dependencies
├── PROJECT_OVERVIEW.txt        # Internship / viva notes
└── README.md                   # This file
```

---

## Quick command cheat sheet (Windows)

```cmd
cd /d "C:\path\to\Title Generator INTERNSHIP MVJ PROJECT"
python -m venv venv
venv\Scripts\activate.bat
python -m pip install -r requirements.txt
python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

Then open: **http://127.0.0.1:8000/docs**

---

## More documentation

See **PROJECT_OVERVIEW.txt** for internship report topics: technologies used, methodology, results, and future scope.

---

## API summary

| Method | URL | Purpose |
|--------|-----|---------|
| GET | `/health` | Check if server is alive |
| POST | `/v1/analyze` | Analyze a media folder and get 3 titles |
| GET | `/docs` | Interactive API documentation (Swagger) |

**Version:** v2.0 (see `app/main.py`)
