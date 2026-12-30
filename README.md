# Agentic Commerce Deep Dive

A sourced guide to agentic commerce: AI agent payment protocols and the identity, discovery, communication and compliance layers around them.

- [Read the website](https://nicsins.github.io/agentic-commerce-deep-dive/)
- [Raw Markdown: deep-dive.md](https://nicsins.github.io/agentic-commerce-deep-dive/deep-dive.md)
- [Agent index: llms.txt](https://nicsins.github.io/agentic-commerce-deep-dive/llms.txt)
- [Full text: llms-full.txt](https://nicsins.github.io/agentic-commerce-deep-dive/llms-full.txt)
- [Glossary: glossary.json](https://nicsins.github.io/agentic-commerce-deep-dive/glossary.json)

## Contributing

Corrections and contributions are welcome through [issues](https://github.com/nicsins/agentic-commerce-deep-dive/issues) and [pull requests](https://github.com/nicsins/agentic-commerce-deep-dive/pulls). See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

© 2026 nicsins, kwizzlesurp and Grokzilla (co-owners)

| Material | License |
| --- | --- |
| Written text in `content/DEEP-DIVE.md`, its copies in `docs/deep-dive.md` and `docs/llms-full.txt`, the rendered page text, `docs/llms.txt`, `docs/glossary.json`, diagrams and this documentation | [CC BY 4.0](LICENSE) |
| Code snippets within the guide, the website's HTML, CSS and JavaScript, and the build scripts and workflow | [MIT](LICENSE-CODE) |
| Vendored third-party parser in `scripts/vendor/marked.cjs` | Its own license, [scripts/vendor/LICENSE-marked](scripts/vendor/LICENSE-marked) |

Third-party quotations and materials retain their original licenses and attribution.

## Build and preview

The generated static website is committed in `docs/`. Edit `content/DEEP-DIVE.md`, then rebuild. Requires Python 3.10+, `beautifulsoup4` and Node.js.

```sh
python3 -m pip install -r requirements.txt
python3 scripts/build.py
python3 scripts/check.py
python3 -m http.server 8000 --directory docs
```

Open http://localhost:8000. The site uses relative links so it also works under a project subpath.

## Publishing

In the repository's Settings → Pages, set **Source** to **GitHub Actions**. The workflow in `.github/workflows/pages.yml` then publishes `docs/` on pushes to `main` while the repository is public. It uses only the built-in GitHub token and needs no additional secrets. While the repository remains private, the workflow is skipped.
