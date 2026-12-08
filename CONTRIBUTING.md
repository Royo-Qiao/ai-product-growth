# Contributing to AI Product Growth

## Bug reports and new features

If an existing feature behaves incorrectly, open a GitHub issue with the version, steps to reproduce, and expected and actual results. The maintainer triages reports and uses the maintainer's own AI token budget to fix confirmed bugs. You do not need to provide credentials.

For a new feature, submit your implementation as a pull request. Describe the use case and how you tested it. The maintainer reviews the change and decides whether to merge it. For security-sensitive reports, follow [SECURITY.md](SECURITY.md).

## Development setup

For the GitHub Repo SEO skill, use Python 3.10+. The runtime and tests use the
standard library. The offline test suite runs without a token or network access:

```bash
git clone https://github.com/Royo-Qiao/ai-product-growth.git
cd ai-product-growth/skills/github-repo-seo
python3 -m unittest discover -s tests -v
```

For reproducible old/new collector comparisons, see
[the offline regression cases](skills/github-repo-seo/evals/README.md). These checks
exercise the scripts against deterministic API fixtures.

A real API smoke test is optional. It reads GitHub data and may require an existing
`gh` login or `GH_TOKEN` / `GITHUB_TOKEN`; keep credentials out of reports and tests:

```bash
python3 scripts/repo_audit.py octocat/Hello-World --json
```

## Pull requests

1. Branch from `main` and keep each change focused.
2. Keep scripts independently runnable and standard-library-only.
3. Run the offline suite. Add regression cases for behavior changes, especially
   partial API failures, missing permissions, incomplete samples, and unknown data.
4. Preserve the evidence boundaries: a read failure is not absence; readiness is
   not rank/growth; topics and copy must be supported by project facts.
5. Keep documentation and CLI examples aligned. Tests must not publish, submit PRs,
   execute target-project programs, or depend on live search ordering.

By participating, you agree to [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).

## Reporting issues

Include the command, repository or relevant README excerpt, expected/actual result,
Python version, and OS. Share redacted errors and observation metadata where useful;
never include tokens. False-positive findings and ungrounded drafts are bugs too.
