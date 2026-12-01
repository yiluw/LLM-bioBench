# LLM-bioBench

Benchmark for evaluating LLMs on biological tasks, built on [Inspect](https://inspect.aisi.org.uk/).

## Layout

- `src/biobench/` – the package
- `scripts/` – to download data, build samples and summarize results
- `tests/`
- `results/`

## Usage

```bash
pip install biobench
inspect eval biobench/celltype --model <model>
```

## License

MIT, see [LICENSE](LICENSE).
