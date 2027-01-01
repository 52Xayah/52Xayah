import os
import json
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen

headers = {"Accept": "application/vnd.github+json", "User-Agent": "52Xayah-profile"}
if os.getenv("GITHUB_TOKEN"):
    headers["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]


def search(status):
    query = f"author:52Xayah is:pr is:public -user:52Xayah {status}"
    params = urlencode({"q": query, "sort": "updated", "order": "desc", "per_page": 5})
    req = Request("https://api.github.com/search/issues?" + params, headers=headers)
    with urlopen(req, timeout=30) as response:
        result = json.load(response)
    if result["incomplete_results"]:
        raise RuntimeError("Partial search results")
    url = "https://github.com/pulls?" + urlencode({"q": query})
    return result, url


merged, merged_url = search("is:merged")
opened, open_url = search("is:open -is:draft")
lines = [
    f"**[{merged['total_count']} merged]({merged_url})** · "
    f"[{opened['total_count']} open, excluding drafts]({open_url})",
    "",
    "Public pull requests outside my own repositories. Recently updated merges:",
    "",
]
for item in merged["items"]:
    url = item["html_url"]
    owner, repo, _, number = url.split("/")[-4:]
    lines.append(f"- [{owner}/{repo} #{number}]({url})")
path = Path("README.md")
before, rest = path.read_text(encoding="utf-8").split("<!-- prs:start -->")
_, after = rest.split("<!-- prs:end -->")
content = before + "<!-- prs:start -->\n" + "\n".join(lines) + "\n<!-- prs:end -->" + after
path.write_text(content, encoding="utf-8", newline="\n")
print(lines[0])
