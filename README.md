# LLM-bioBench

Benchmark for evaluating LLMs on single-cell biology tasks, built on [Inspect](https://inspect.aisi.org.uk/).

> Work in progress: repository skeleton only.

## Layout

- `src/biobench/` – the installable package (what users get via `pip install`)
- `scripts/` – developer-only tooling to download data, build samples and summarize results
- `tests/` – tests
- `results/` – published result summaries

## Usage (planned)

```bash
pip install biobench
inspect eval biobench/celltype --model <model>
```

## License

MIT, see [LICENSE](LICENSE).
