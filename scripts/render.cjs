// Renders Markdown to HTML and renders individual inline Markdown strings.
const fs = require("fs");
const { marked } = require("./vendor/marked.cjs");
const input = JSON.parse(fs.readFileSync(0, "utf8"));
const escape = (s) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
marked.use({
  gfm: true,
  breaks: false,
  renderer: {
    html(first) {
      const value = typeof first === "object" ? first.text : first;
      const v = value.trim();
      if (v === "</a>" || /^<a id="[A-Za-z0-9_.:-]+">(<[/]a>)?$/.test(v)) return value;
      if (v === "<details>" || v === "</details>") return value;
      if (/^<details>\s*<summary>.*<\/summary>$/s.test(v)) return value;
      if (/^<summary>.*<\/summary>$/s.test(v)) return value;
      // Literal protocol placeholders, such as <chainId>, remain visible text.
      return escape(value);
    }
  }
});
const output = {
  html: input.doc === undefined ? "" : marked.parse(input.doc),
  inline: (input.inline || []).map((s) => marked.parseInline(s))
};
process.stdout.write(JSON.stringify(output));
