# Dhātu mango game

A browser game for learning Sanskrit verb forms: 35 roots, parasmaipada and ātmanepada, all ten lakāras, passive, kṛdanta, causative and desiderative forms, in Devanagari and IAST.

Play: https://jyotishakalyani.github.io/sanskrit-dhatu-game/

Sister game for noun cases: https://jyotishakalyani.github.io/vibhakti-game/

## Put it in a blog

```html
<p><a href="https://jyotishakalyani.github.io/sanskrit-dhatu-game/" target="_blank" rel="noopener">Open the game full screen</a></p>
<iframe src="https://jyotishakalyani.github.io/sanskrit-dhatu-game/" style="width:100%;height:850px;border:0" title="Dhātu mango game" loading="lazy"></iframe>
```

## Files

- `index.html`: the finished game, one self-contained page
- `template.html`: the source; edit this one
- `data.json`: the verb forms
- `gen.py`: makes `data.json` with the [vidyut](https://pypi.org/project/vidyut/) Pāṇinian generator (`python gen.py data.json`)
- `build.js`: puts the data into the template, writes `index.html` and tests every question (`node build.js`)

The verb forms are generated. The meanings, rules and example sentences have not yet been reviewed by an expert; corrections are welcome.
