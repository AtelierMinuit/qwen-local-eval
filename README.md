# Qwen Local Eval

Independent, bilingual evaluation starter kit for Qwen models on Apple Silicon and other platforms. Uses synthetic Spanish-language tasks and an OpenAI-compatible chat endpoint. No real case files, API keys, or private infrastructure are included.

## Quick start / Inicio rápido

Requires Python 3.10+ and a running Ollama server with a Qwen model installed.

```sh
ollama pull qwen3.5:9b
python3 eval.py --model qwen3.5:9b
python3 -m unittest discover -s tests -v
```

For Alibaba Cloud Model Studio, set `QWEN_BASE_URL` to your workspace-specific OpenAI-compatible HTTPS endpoint and `QWEN_API_KEY` in your environment; pass the model ID with `--model`. Cloud calls may incur costs. Default endpoint: local Ollama only. See [official API documentation](https://www.alibabacloud.com/help/en/model-studio/compatibility-of-openai-with-dashscope).

## Evaluation methodology / Metodología

The included dataset uses fictional cultural programming and Spanish text. Each case asks for a single JSON object. Exact expected values are checked deterministically, with no LLM judge. The runner reports validity, accuracy, elapsed time and errors. These are smoke tests, not a representative model-quality benchmark. No results are claimed for models that have not been run.

El objetivo es explorar inferencia local, extracción estructurada y evaluación reproducible en español de Chile. No se utilizan expedientes ni datos personales reales.

Independent project; not affiliated with or endorsed by Alibaba Cloud or the Qwen team. Model licenses are separate from this project's MIT license.

## Roadmap

- Expand Spanish-language synthetic datasets.
- Compare local and API model behavior on identical cases.
- Add tool-calling and MCP evaluation without access to real user files.
- Publish reproducible model and hardware metadata with measured results.
