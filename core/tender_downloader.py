import requests

def download_pdf(url, save_path):
    headers = {"User-Agent": "Mozilla/5.0"}
    r = requests.get(url, headers=headers, timeout=15)

    with open(save_path, "wb") as f:
        f.write(r.content)

    return save_path
