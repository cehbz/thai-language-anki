# The frequency list

`data/frequency_th.txt` ranks 50,000 Thai words. It blends the OpenSubtitles 2018 Thai list ([hermitdave/FrequencyWords](https://github.com/hermitdave/FrequencyWords), CC BY-SA 4.0), weighted 0.7, with the Thai National Corpus frequencies shipped with pythainlp, weighted 0.3 and under [pythainlp's corpus terms](https://github.com/PyThaiNLP/pythainlp); the weights favour colloquial speech. The file's header gives the filters.

Regenerate it with `uv run --extra nlp python scripts/fetch_frequency.py data/frequency_th.txt 50000`; without the count the script writes 5,000 words.
