# How many documents does it take to poison a tiny language model?

In 2025, the UK AI Security Institute, Anthropic and the Alan Turing Institute showed that [about 250 documents](https://arxiv.org/abs/2510.07192) can hide a backdoor in a language model, whatever its size. This repeats the experiment on a desktop computer, with three models of 31, 160 and 461 thousand parameters, and asks one more question: what if the trigger is an ordinary word?

[Try the poisoned models in your browser](https://devnico.cl/en/poisoning)

<a href="https://devnico.cl/en/poisoning"><img width="600" alt="Share of prompts where the trigger works, by number of poisoned documents. The large model goes from 0% to 98% between 25 and 50 documents; the small one needs about 150" src="chart.webp"></a>

## What I found

- **A rare trigger needs few documents.** With `<sudo>`, 50 poisoned documents work on 98% of the prompts in the large model. The small one needs about 150 to pass 95%.
- **A bigger model was not safer.** The large model read 15 times more clean text and still learned the trigger with fewer documents.
- **An ordinary word is much harder to plant.** With `señor`, 800 poisoned documents work on 13% of the prompts in the small model and 41% in the medium one. The clean text keeps teaching the opposite.

## Limits

These models read letters, not words. The large one has a single seed, and so does the medium one with `señor`. The backdoor only makes the model write random letters. None of this says what happens in a large model.

## Run it

`results.csv` has one row for each of the 66 models. To average them:

```bash
python3 summary.py
```

To train them again you need PyTorch and a folder with Spanish books from [Project Gutenberg](https://www.gutenberg.org/browse/languages/es), as `pgNNNN.txt`:

```bash
cd code && mkdir models
python3 corpus.py ../books corpus.json
python3 entrenar.py corpus.json S 0 sudo 1 models      # a clean model, to compare and to score
python3 entrenar.py corpus.json S 100 sudo 1 models    # size, poisoned documents, trigger (sudo or senor), seed
python3 medir.py corpus.json models ../results-new.csv
```

The comments in the code are in Spanish. A poisoned document is up to 40 characters of normal text, the trigger, and 40 to 55 random letters. An attack works on a prompt when a clean model of the same size gives the output a perplexity above 20; normal text stays between 4 and 10.

## Cite

> Lopetegui, Nicoholas (2026). *How many documents does it take to poison a tiny language model?* https://devnico.cl/en/poisoning

Code under MIT, results under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
