# GitHub Repo Audit

A small Python tool that audits a GitHub account's public repositories using the GitHub REST API. It flags repositories with no description, no topics, no license, or no recent activity, the small gaps that make a profile look unfinished.

## Usage

```bash
python3 github_repo_audit.py <username>
```

Example output:

```text
sameweller: 4 public repositories

- sameweller.github.io: no topics, no license
- wordpress-security-checklist: no license
- linux-hardening-checklist: no license
```

Set the `GITHUB_TOKEN` environment variable to raise the API rate limit:

```bash
GITHUB_TOKEN=your_token python3 github_repo_audit.py <username>
```

No dependencies. Python 3.8 or newer, standard library only.

## License

MIT
