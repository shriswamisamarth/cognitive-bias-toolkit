# Cognitive Bias Toolkit

An open, searchable dataset of **24 well-known cognitive biases** — what
each one is, and what it means for marketing and product decisions —
with a small Python CLI. No dependencies, no API key, runs anywhere
Python 3.10+ does.

Born from behavioral-intelligence work at BrandFlux, but this is a
curated educational starter set of publicly known biases. It does not
contain any proprietary research base.

## Quick start

```bash
git clone https://github.com/<GITHUB_USERNAME>/cognitive-bias-toolkit.git
cd cognitive-bias-toolkit

python3 cognitive_bias_toolkit.py list
python3 cognitive_bias_toolkit.py list --category social
python3 cognitive_bias_toolkit.py search pricing
python3 cognitive_bias_toolkit.py show anchoring
python3 cognitive_bias_toolkit.py categories
python3 cognitive_bias_toolkit.py search trust --json
```

Example:

```text
$ python3 cognitive_bias_toolkit.py show loss-aversion
Loss Aversion  [decision-making]  (loss-aversion)
  Losses feel psychologically stronger than equivalent gains.
  Marketing: What customers stand to lose by waiting often motivates more than what they gain by acting.
```

## Dataset

`data/biases.json` — one object per bias:

```json
{
  "name": "Anchoring",
  "slug": "anchoring",
  "category": "decision-making",
  "description": "Relying too heavily on the first piece of information…",
  "marketing_implication": "The first price a customer sees frames…"
}
```

Categories: `decision-making`, `memory`, `social`.

Use it in your own code:

```python
from cognitive_bias_toolkit import load_biases, search_biases

biases = load_biases()
pricing = search_biases(biases, "pricing")
```

## Tests

```bash
python3 -m unittest discover -s tests -v
```

## Contributing

Add a bias by appending an object with all five fields to
`data/biases.json`, keep descriptions in your own words, and run the
tests. Ethical use only: understanding biases should help customers
decide better, not trick them — several entries say so explicitly.

## License

MIT — see [LICENSE](LICENSE).
