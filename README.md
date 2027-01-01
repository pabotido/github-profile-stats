# GitHub Profile Stats

[![Tests](https://github.com/pabotido/github-profile-stats/actions/workflows/test.yml/badge.svg)](https://github.com/pabotido/github-profile-stats/actions/workflows/test.yml)

Look up any GitHub user and see their followers, following, public
repositories, total stars, top repositories and main languages — live from
the [GitHub REST API](https://docs.github.com/en/rest). No token or account
needed.

**Live demo:** http://felixdaudevoriginal.me/github-profile-stats/?user=pabotido

Tip: share a profile with the `?user=` link, for example
`?user=torvalds`, or use the **Copy link** button on the page.

## Web version

Open the live demo above, or open `index.html` in a browser. Type a GitHub
username and press **Look up**. The page calls:

- `GET https://api.github.com/users/{username}`
- `GET https://api.github.com/users/{username}/repos`

## Desktop version

A small window app written in Python (standard library only):

```bash
python app.py
```

Type a username, press **Look up** (or Enter), and the stats appear in
the window.

## Tests

```bash
python -m unittest discover -v
```

The tests run offline with fake GitHub API responses, and GitHub Actions
runs them on every push and pull request.

## Tiếng Việt

Công cụ tra cứu nhanh một tài khoản GitHub bất kỳ: người theo dõi, số
repo công khai, tổng số sao, các repo nổi bật và ngôn ngữ lập trình chính.
Dữ liệu lấy trực tiếp từ GitHub REST API, không cần token.

Dùng thử tại: http://felixdaudevoriginal.me/github-profile-stats/?user=pabotido

Bản desktop chạy bằng `python app.py` (chỉ dùng thư viện chuẩn của Python).

## Support

Questions or problems: open an issue, or ask in
[Discussions](https://github.com/pabotido/github-profile-stats/discussions).

## Contributors

Thanks to everyone who helps improve this tool:

- [@pabotido](https://github.com/pabotido) — author
- [@phudau-lab](https://github.com/phudau-lab) — contributor

## License

MIT
