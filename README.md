# Awesome Local language models

Estimate the raw storage floor of quantized weights.

## Decision

Compare 16-bit and 4-bit representations for the same parameter count. Round partial bytes upward. Before loading a model measure resident memory separately and repeat with a longer context to see cache growth. No download is needed for this baseline.

## Reading path

1. [Inspect local inference options](https://github.com/ggml-org/llama.cpp)
2. [Compare quantization methods](https://huggingface.co/docs/transformers/main/en/quantization/overview)
3. [Budget for cached attention](https://huggingface.co/docs/transformers/main/en/kv_cache)

## Reproduce the example

Run `python3 example.py` with Python 3.11 or later. Each assertion below runs offline. A successful run prints `All examples passed`.

```python
def weight_bytes(parameters, bits):
    if parameters < 0 or bits < 1:
        return None
    return (parameters * bits + 7) // 8

assert weight_bytes(3,4) == 2
assert weight_bytes(1000,16) == 2000
assert weight_bytes(4,0) is None
```

## Limitations

Excludes quantization scales, metadata, runtime buffers and the key-value cache. Never use this lower bound as a hardware guarantee. CI checks the Python reference behavior only. External pages and framework integrations require separate verification.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
