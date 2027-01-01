# GitHub Profile Stats

A small tool that looks up any GitHub user and shows their followers,
following, public repositories, total stars, top repositories and main
languages — live from the [GitHub REST API](https://docs.github.com/en/rest).
No token or account needed.

## Web version

Open `index.html` in a browser (or the GitHub Pages site for this repo),
type a GitHub username and press **Look up**. The page calls:

- `GET https://api.github.com/users/{username}`
- `GET https://api.github.com/users/{username}/repos`

## Desktop version

A small window app written in Python (standard library only):

```bash
python app.py
```

Type a username, press **Look up** (or Enter), and the stats appear in
the window.

## Support

Questions or problems: open an issue in this repository.

## License

MIT
