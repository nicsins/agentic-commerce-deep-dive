# Contributing

Corrections and contributions are welcome. Merchants, developers, protocol maintainers, researchers and curious readers can help make this guide more accurate and useful through GitHub [issues](https://github.com/nicsins/agentic-commerce-deep-dive/issues) and [pull requests](https://github.com/nicsins/agentic-commerce-deep-dive/pulls).

## Propose a correction

1. Search existing issues to see whether the problem has already been reported.
2. Open an [issue](https://github.com/nicsins/agentic-commerce-deep-dive/issues/new) or a pull request.
3. Include a link to the section, the protocol and its version where relevant, the current wording, and your suggested wording.
4. **Cite a source for every factual correction**, preferably a link to the official specification, documentation or another primary source. Say which part of the source supports the change. Small spelling or formatting fixes do not need a source.
5. For a new protocol or additional explanation, include who maintains it, what it does, and links to its primary sources. Disclose any affiliation or conflict of interest.

For a pull request, edit `content/DEEP-DIVE.md`. Update the Sources list when adding a reference. Add an entry to the Changelog and keep existing heading anchors stable where possible so shared links continue to work. Run `python3 scripts/build.py` and `python3 scripts/check.py`, and commit the regenerated `docs/` files with your change.

Maintainers review proposals against primary sources, separate documented issues from potential risks, and apply the same evidence standard to every protocol, including their own. Contributors are credited unless they request different credit or no public credit. We welcome polite, constructive discussion.

## Security

Do not include passwords, private keys, recovery phrases or other secrets in issues or pull requests. Do not publish details of a previously undisclosed vulnerability in a public issue. If private vulnerability reporting is enabled, use the **Report a vulnerability** option on the repository's Security page. Otherwise, open a public issue asking for a private contact method, without sharing the vulnerability details.

## License for contributions

By submitting a contribution for inclusion, you confirm that you have the right to submit it and agree that it will be licensed under the same terms as the rest of this project:

- **Text and other written content:** [Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE), with attribution to nicsins, kwizzlesurp and Grokzilla (co-owners), while retaining credit for contributors as described above.
- **Code snippets, website code and scripts:** [MIT License](LICENSE-CODE), © 2026 nicsins, kwizzlesurp and Grokzilla (co-owners).

Quote only as much third-party material as necessary, attribute it, and identify anything that remains under a different license.
