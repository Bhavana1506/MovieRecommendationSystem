# Movie Recommendation System (Streamlit)

A simple content-based movie recommendation app built with Streamlit. It loads precomputed similarity scores and shows top similar movies with posters fetched from TMDB.

## Requirements

- Python 3.12 (recommended)
- Virtual environment (recommended)

Install dependencies:

```bash
pip install -r requirements.txt
```

## Data files

Place these files in the project root:
- `movie_list.pkl`
- `similarity.pkl`

These are already included in this repository.

## TMDB API Key

The app uses TMDB to fetch posters. Set an environment variable `TMDB_API_KEY` with your key. A default key is also used in code, but it's recommended to set your own:

```powershell
# PowerShell (Windows)
$env:TMDB_API_KEY="YOUR_TMDB_API_KEY"
```

```bash
# bash (Linux/Mac)
export TMDB_API_KEY="YOUR_TMDB_API_KEY"
```

## Run the app

```bash
streamlit run app.py
```

or with explicit Python in the venv on Windows:

```powershell
.\myenv\\Scripts\\python.exe -m streamlit run app.py
```

## Notes

- Virtual environment is ignored via `.gitignore`.
- If fewer than 5 recommendations are available, the UI adapts dynamically.
- API/network errors are handled gracefully; a missing poster shows a caption instead of failing.
