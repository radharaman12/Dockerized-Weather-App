# 🌤️ Weather App (Flask + Docker)

A simple, beginner-friendly web application that shows the current weather
for any city using the OpenWeatherMap API. Built with Python Flask on the
backend and plain HTML/CSS/JavaScript on the frontend, and fully
containerized with Docker.

This project is designed as a learning exercise for **Python web
development** and **basic DevOps / Docker concepts**. It can be built, run,
and demonstrated in about 2–3 hours.

---

## 1. Project Overview

The app lets a user type a city name into a search box and click "Search".
The Flask backend calls the OpenWeatherMap API, retrieves the current
weather, and returns it to the frontend, which displays:

- City name
- Current temperature (°C)
- Weather condition/description
- Humidity (%)
- Wind speed (m/s)

If the city doesn't exist or the API call fails, a clear error message is
shown instead.

---

## 2. Features

- Clean, responsive, single-page UI (no page reloads, uses `fetch`)
- Simple Flask backend with two routes (`/` and `/weather`)
- Talks to the free OpenWeatherMap "Current Weather" API
- API key is read from an environment variable — never hard-coded
- Friendly error handling (city not found, missing key, network errors)
- Fully containerized with Docker, using port mapping to reach the host
- No database, no authentication, no complicated JavaScript frameworks

---

## 3. Technologies Used

| Layer      | Technology                     |
|------------|---------------------------------|
| Backend    | Python 3, Flask, requests       |
| Frontend   | HTML5, CSS3, Vanilla JavaScript |
| Weather API| OpenWeatherMap                  |
| Container  | Docker                          |

---

## 4. Project Structure

```text
weather-app/
│
├── app.py                # Flask backend (routes + API calls)
├── requirements.txt       # Python dependencies
├── Dockerfile              # Instructions to build the Docker image
├── .dockerignore           # Files excluded from the Docker build context
├── .gitignore               # Files excluded from git
├── README.md                 # This file
│
├── templates/
│   └── index.html           # Main HTML page (search form + result UI)
│
└── static/
    └── style.css              # Styling for the page
```

---

## 5. Prerequisites

Before you start, make sure you have:

- **Python 3.10+** installed (`python --version`)
- **pip** (comes with Python)
- **Docker Desktop** (or Docker Engine) installed and running
- A free **OpenWeatherMap API key** (see next section)
- Internet access (the app calls an external API)

---

## 6. How to Get an OpenWeatherMap API Key

1. Go to https://openweathermap.org/ and click **Sign Up** (it's free).
2. Verify your email address.
3. Log in and go to the **API keys** tab in your account
   (https://home.openweathermap.org/api_keys).
4. Copy the default key shown there (or generate a new one).
5. **Note:** A newly created key can take up to a couple of hours to
   activate. If you get a "401 Invalid API key" error right after signing
   up, wait a bit and try again.

Keep this key private — never commit it to git or put it inside the
Dockerfile or source code.

---

## 7. How to Run Locally (Without Docker)

These steps run the Flask app directly on your machine, useful for quick
development and testing.

```bash
# 1. Move into the project folder
cd weather-app

# 2. Create a virtual environment (recommended)
python -m venv venv

# 3. Activate the virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows (PowerShell):
venv\Scripts\Activate.ps1

# 4. Install dependencies
pip install -r requirements.txt

# 5. Set the API key as an environment variable
# On macOS/Linux:
export OPENWEATHER_API_KEY="your_api_key_here"
# On Windows (PowerShell):
$env:OPENWEATHER_API_KEY="your_api_key_here"

# 6. Run the app
python app.py
```

Now open your browser at: **http://localhost:5000**

---

## 8. How to Build the Docker Image

Make sure Docker Desktop/Engine is running, then from inside the
`weather-app` folder run:

```bash
docker build -t weather-app .
```

This reads the `Dockerfile`, installs dependencies, and packages the app
into an image named `weather-app`.

---

## 9. How to Run the Docker Container

Run the container and pass in your API key as an environment variable:

```bash
docker run -d -p 5000:5000 -e OPENWEATHER_API_KEY="YOUR_API_KEY" --name weather-app weather-app
```

Explanation of flags:

- `-d` → run the container in the background (detached mode)
- `-p 5000:5000` → map port 5000 on your machine to port 5000 in the container
- `-e OPENWEATHER_API_KEY="..."` → pass the API key as an environment variable
- `--name weather-app` → give the container a friendly name
- `weather-app` (last argument) → the image to run

Now open your browser at: **http://localhost:5000**

---

## 10. How to Pass the API Key to Docker

There are a few common ways:

**Option A — Directly on the command line (quick, shown above):**
```bash
docker run -d -p 5000:5000 -e OPENWEATHER_API_KEY="YOUR_API_KEY" --name weather-app weather-app
```

**Option B — Using an `.env` file (recommended for real projects):**

Create a file named `.env` (already excluded by `.gitignore`) containing:
```text
OPENWEATHER_API_KEY=your_api_key_here
```

Then run:
```bash
docker run -d -p 5000:5000 --env-file .env --name weather-app weather-app
```

Either way, the key never appears inside the image or the source code.

---

## 11. Example Docker Commands (Full Cheat Sheet)

```bash
# Build the image
docker build -t weather-app .

# Run the container
docker run -d -p 5000:5000 -e OPENWEATHER_API_KEY="YOUR_API_KEY" --name weather-app weather-app

# List running containers
docker ps

# View container logs (useful for debugging)
docker logs weather-app

# Follow logs in real time
docker logs -f weather-app

# Stop the container
docker stop weather-app

# Remove the container
docker rm weather-app

# Remove the image (optional cleanup)
docker rmi weather-app
```

---

## 12. How to Test the Application

1. **Search for a valid city**
   - Open http://localhost:5000
   - Type `London` (or any real city) and click **Search**
   - Expect: city name, temperature, description, humidity, and wind speed
     are displayed.

2. **Search for an invalid city**
   - Type something like `asdkjaskjd` and click **Search**
   - Expect: an error message like *"City 'asdkjaskjd' not found."*

3. **Test with an empty search**
   - Click **Search** with nothing typed
   - Expect: *"Please enter a city name."*

4. **Test without an API key**
   - Run the container without `-e OPENWEATHER_API_KEY=...`
   - Search any city
   - Expect: *"Server is missing OPENWEATHER_API_KEY..."* error message

5. **Check Docker container logs**
   ```bash
   docker logs weather-app
   ```
   You should see Flask startup logs and incoming request logs.

6. **Verify the app works through localhost:5000**
   - Confirm the browser loads the page and searches work as expected
     while the container is running.

---

## 13. Common Errors and Solutions

| Problem | Likely Cause | Solution |
|---|---|---|
| `Server is missing OPENWEATHER_API_KEY` | Forgot to pass the env variable | Add `-e OPENWEATHER_API_KEY="..."` to `docker run` |
| `Invalid API key` (401) | Key is wrong or not yet activated | Double-check the key; new keys can take up to ~2 hours to activate |
| `City not found` (404) | Typo in city name | Check spelling, try a well-known city like `Paris` |
| Browser shows "connection refused" | Container not running / wrong port | Run `docker ps` to confirm it's up; check `-p 5000:5000` |
| `Could not reach the weather service` | No internet access from container | Check your network/firewall settings |
| Port already in use | Another process is using port 5000 | Use `-p 5001:5000` and open `localhost:5001` instead |
| Changes to code not reflected | Old image is cached | Rebuild with `docker build -t weather-app .` after code changes |

---

## 14. Basic DevOps Concepts Demonstrated

This small project touches on several real-world DevOps fundamentals:

- **Application Containerization** — The entire app (code + dependencies)
  is packaged into a single, portable Docker image that runs the same way
  everywhere.
- **Docker Images** — A read-only template (built from the `Dockerfile`)
  containing the app and its dependencies.
- **Docker Containers** — A running instance of the image; you can start,
  stop, and remove containers independently of the image itself.
- **Environment Variables** — Secrets like the API key are injected at
  runtime instead of being baked into the image or code, following the
  [12-Factor App](https://12factor.net/config) methodology.
- **Dependency Management** — `requirements.txt` pins exact package
  versions so the app installs identically on any machine.
- **Port Mapping** — `-p 5000:5000` connects a port on the host machine to
  a port inside the isolated container network.
- **Reproducible Deployment** — Anyone with Docker installed can run
  `docker build` + `docker run` and get an identical, working app, with no
  "it works on my machine" problems.
- **Basic CI/CD Possibilities** — This `Dockerfile` could easily be
  plugged into a CI/CD pipeline (e.g. GitHub Actions) that automatically
  builds the image, runs tests, and pushes it to a registry like Docker
  Hub whenever code is pushed — a natural next step beyond this project.

---

## 15. License

This project is provided for educational purposes. Feel free to use and
modify it for learning, coursework, or demos.
