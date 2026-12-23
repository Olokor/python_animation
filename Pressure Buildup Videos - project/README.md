# Pressure buildup pair - how to render

New in this folder: `rich.py`, a richer-graphics layer on top of your engine. No old file was changed.
It adds cut-away wells, amber for pressure, leader-line labels, honesty notes, source receipts, a pore magnifier,
typeset formulas with Greek letters drawn as shapes, animated Horner and derivative plots, and keyword boxes in captions.

Fonts: Caveat and Patrick Hand as before. `rich.py` also uses Arial (labels and plots) and Georgia (formulas), and Windows already has both.

PowerShell, from this folder:

```
python ep11_shut_in_on_purpose.py check
python ep12_horner_plot.py check
foreach ($e in "ep11_shut_in_on_purpose","ep12_horner_plot") { python "$e.py" all }
```

Outputs go to `out\<episode>\`: `<title>.mp4`, `<title> - thumbnail.png`, `<title>.srt`, plus voice and music stems.

To use the new graphics in any future episode: `import rich as R`, then for example
`R.label(...)`, `R.note([...])`, `R.receipt(...)`, `R.loupe(..., lambda c_: R.pores(...))`, `R.eq([...])`,
and `kw={'key': 'word'}` on a beat to box that word in the caption. See the docstring at the top of `rich.py`.
