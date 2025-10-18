YOUTUBE_API_KEY = os.environ[AIzaSyBA7vl3Z1OSSMb3mktfk-OqxFFyoN9VNiE]
YOUTUBE_CHANNEL_ID = os.environ[https://www.youtube.com/@phenixoffi]
DISCORD_WEBHOOK = os.environ[https://discord.com/api/webhooks/1429175460050243795/XlMjvAznZo2klyKU2S63l-u4n22EkiimhhA1PDgCqQsIYlVEIrhqga6_E_m1JEUavhAE]

def get_subs():
    url = f"https://www.googleapis.com/youtube/v3/channels?part=statistics&id={YOUTUBE_CHANNEL_ID}&key={YOUTUBE_API_KEY}"
    r = requests.get(url, timeout=10)
    r.raise_for_status()
    data = r.json()
    return int(data["items"][0]["statistics"]["subscriberCount"])

def post_discord(msg):
    payload = {"content": msg}
    requests.post(DISCORD_WEBHOOK, json=payload, timeout=10)

def main():
    current = get_subs()
    # file that stores last count
    fname = "last_count.txt"
    try:
        with open(fname, "r") as f:
            last = int(f.read().strip())
    except Exception:
        last = current

    if current > last:
        gained = current - last
        post_discord(f"🎉 Nouveau abonné{'s' if gained>1 else ''} ! +{gained} — Total: **{current}**")
        # update file and commit is handled by workflow
    # write current to file
    with open(fname, "w") as f:
        f.write(str(current))

if __name__ == "__main__":
    main()
.github/workflows/check.yml
