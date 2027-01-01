"""GitHub Profile Stats - desktop window version.

Uses the GitHub REST API (https://api.github.com) to show a user's
followers, public repos, total stars and top repositories.
No token and no third-party packages needed: just run `python app.py`.
"""

import json
import tkinter as tk
import urllib.error
import urllib.request

API = "https://api.github.com"


def get_json(url):
    request = urllib.request.Request(
        url, headers={"Accept": "application/vnd.github+json",
                      "User-Agent": "github-profile-stats"})
    with urllib.request.urlopen(request, timeout=15) as response:
        return json.load(response)


def fetch_stats(username):
    """Return a dict of profile stats for `username` from the GitHub API."""
    user = get_json(f"{API}/users/{username}")
    repos = get_json(f"{API}/users/{username}/repos?per_page=100&sort=updated")
    own = [r for r in repos if not r["fork"]]
    top = sorted(own, key=lambda r: r["stargazers_count"], reverse=True)[:5]
    languages = {}
    for repo in own:
        if repo["language"]:
            languages[repo["language"]] = languages.get(repo["language"], 0) + 1
    return {
        "login": user["login"],
        "name": user.get("name") or user["login"],
        "joined": user.get("created_at", "")[:10],
        "location": user.get("location") or "",
        "followers": user["followers"],
        "following": user["following"],
        "public_repos": user["public_repos"],
        "total_stars": sum(r["stargazers_count"] for r in own),
        "total_forks": sum(r.get("forks_count", 0) for r in own),
        "top_repos": [(r["name"], r["stargazers_count"]) for r in top],
        "languages": sorted(languages.items(), key=lambda kv: -kv[1]),
    }


def format_comparison(a, b):
    rows = [
        ("Followers", a["followers"], b["followers"]),
        ("Following", a["following"], b["following"]),
        ("Public repos", a["public_repos"], b["public_repos"]),
        ("Total stars", a["total_stars"], b["total_stars"]),
        ("Total forks", a["total_forks"], b["total_forks"]),
    ]
    lines = [f"Comparison: @{a['login']} vs @{b['login']}", ""]
    for label, va, vb in rows:
        mark_a = " *" if va > vb else ""
        mark_b = " *" if vb > va else ""
        lines.append(f"{label}: {va}{mark_a}  vs  {vb}{mark_b}")
    return "\n".join(lines)


def format_stats(stats):
    lines = [
        f"{stats['name']} (@{stats['login']})",
        f"Joined: {stats['joined']}" + (f"    {stats['location']}" if stats["location"] else ""),
        "",
        f"Followers: {stats['followers']}    Following: {stats['following']}",
        f"Public repos: {stats['public_repos']}    Total stars: {stats['total_stars']}    Forks: {stats['total_forks']}",
        "",
        "Top repositories:",
    ]
    lines += [f"  {name}  ★ {stars}" for name, stars in stats["top_repos"]]
    if stats["languages"]:
        lines += ["", "Languages: " + ", ".join(
            f"{lang} ({count})" for lang, count in stats["languages"])]
    return "\n".join(lines)


def main():
    window = tk.Tk()
    window.title("GitHub Profile Stats")
    window.geometry("460x560")

    tk.Label(window, text="GitHub username:", font=("Arial", 12)).pack(pady=(14, 4))
    entry = tk.Entry(window, font=("Arial", 14), justify="center")
    entry.insert(0, "pabotido")
    entry.pack()
    tk.Label(window, text="Compare with (optional):", font=("Arial", 12)).pack(pady=(10, 4))
    compare_entry = tk.Entry(window, font=("Arial", 14), justify="center")
    compare_entry.pack()

    output = tk.Label(window, text="", font=("Consolas", 11),
                      justify="left", anchor="nw")
    output.pack(pady=14, padx=18, fill="both", expand=True)

    def lookup():
        username = entry.get().strip()
        if not username:
            return
        output.config(text="Loading…")
        window.update_idletasks()
        try:
            stats = fetch_stats(username)
            text = format_stats(stats)
            other = compare_entry.get().strip()
            if other and other.lower() != username.lower():
                text += "\n\n" + format_comparison(stats, fetch_stats(other))
            output.config(text=text)
        except urllib.error.HTTPError as err:
            output.config(text="User not found." if err.code == 404
                          else f"GitHub API error: {err.code}")
        except Exception as err:  # network problems etc.
            output.config(text=f"Could not reach GitHub API:\n{err}")

    tk.Button(window, text="Look up", font=("Arial", 13),
              command=lookup).pack(pady=(10, 0))
    entry.bind("<Return>", lambda _event: lookup())
    lookup()
    window.mainloop()


if __name__ == "__main__":
    main()
