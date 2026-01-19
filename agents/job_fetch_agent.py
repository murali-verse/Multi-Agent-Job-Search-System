import requests
from config import ADZUNA_APP_ID, ADZUNA_APP_KEY, COUNTRY

def fetch_jobs(search_query, results=30):
    url = f"https://api.adzuna.com/v1/api/jobs/{COUNTRY}/search/1"

    params = {
        "app_id": ADZUNA_APP_ID,
        "app_key": ADZUNA_APP_KEY,
        "what": search_query,
        "results_per_page": results
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()

        data = response.json()
        if "results" not in data:
            return []

        jobs = []
        for job in data["results"]:
            jobs.append({
                "title": job.get("title", "N/A"),
                "company": job.get("company", {}).get("display_name", "N/A"),
                "location": job.get("location", {}).get("display_name", "N/A"),
                "url": job.get("redirect_url", "#")
            })

        return jobs

    except Exception as e:
        print("Job fetch error:", e)
        return []
