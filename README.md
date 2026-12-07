# AI Product Growth

Skills and playbooks for making AI products easier to discover, evaluate, and
adopt. The first skill audits GitHub repository discoverability and prepares
README, metadata, and promotion drafts grounded in project evidence.

| Skill | What it does |
| --- | --- |
| [GitHub Repo SEO](skills/github-repo-seo/) | Reviews README and metadata, samples GitHub search, checks awesome-list candidates, and drafts improvements. |

## Quickstart

Requires Python 3.10+. The offline audit reads a local repository's documentation
and reports evidence and gaps.

```bash
git clone https://github.com/Royo-Qiao/ai-product-growth.git
cd ai-product-growth
python3 skills/github-repo-seo/scripts/analyze.py /path/to/repository --offline --json
```

See the [skill guide](skills/github-repo-seo/README.md) for agent installation,
online audits, options, and example reports.

[Contributing](CONTRIBUTING.md) · [MIT License](LICENSE)
