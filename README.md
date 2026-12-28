# Bepixeled Sans

A sans-serif pixel font for [Besprited](https://github.com/veritaware/Besprited),
intended to replace Pixeloid Sans as the main UI font.

**Status:** repository set up; glyphs not drawn yet (the source holds only `space`).

## Metrics

These mirror `pixeloid-sans.ttf` as Besprited loads it (size 9), so that the new
font can be swapped in without changing the layout.

| Metric                        | Pixels |
|-------------------------------|-------:|
| Font size (em)                |      9 |
| Cap height, ascender, digits  |      7 |
| x-height                      |      5 |
| Descender                     |      2 |
| Ascent (room for accents)     |      9 |
| Descent                       |      2 |
| Line height                   |     11 |
| Space advance                 |      3 |
| Default side bearing          | 0 left, 1 right |

A typical capital is therefore 5 × 7 px with a 6 px advance. Proportional widths
are fine: narrow and wide glyphs take what they need, plus 1 px of spacing.

The 9 px is the em size, not the height of a capital. Capitals plus descenders
fill those 9 px; accents on capitals use the 2 px above.

## Character coverage

| Script             | Unicode range |
|--------------------|---------------|
| Basic Latin        | U+0020–U+007E |
| Latin-1 Supplement | U+00A0–U+00FF |
| Latin Extended-A   | U+0100–U+017F |
| Latin Extended-B   | U+0180–U+024F |
| Greek and Coptic   | U+0370–U+03FF |
| Cyrillic           | U+0400–U+04FF |

Unassigned code points in these ranges are skipped. Pixeloid Sans also has some
characters in each of these scripts; check for regressions before replacing it.

## Workflow

1. **Keep to the grid** above.
2. **Draw the test set first:** `HOnoadbpg 0123`. Try it in the real Besprited UI
   before drawing the rest.
3. **Edit the source**, `src/bepixeled-sans.bdf`, and commit it. It is plain text,
   so diffs and reviews work. The TTF is a build output and is not committed.
4. **Build** the TTF and try it.

## Editing

Use [Bits'N'Picas](https://github.com/kreativekorp/bitsnpicas), which edits glyphs
on a pixel grid and reads and writes BDF:

```sh
./build.py                          # downloads tools/BitsNPicas.jar on first run
java -jar tools/BitsNPicas.jar      # open the editor, then File > Open
```

Save back as BDF and review the diff before committing. Bits'N'Picas rewrites
the header on save (for example `SIZE` becomes 11 and glyphs are renamed to
`U+xxxx`), which is harmless to the build. `FONT_ASCENT` must stay 9 and
`FONT_DESCENT` 2.

Version 2.2.2 crashes when writing a BDF in which no glyph has any width or
pixels, so add your first glyphs before saving over the source.

## Building

Requires Python 3.8+ and Java (tested with OpenJDK 11).

```sh
./build.py
```

The output is `build/bepixeled-sans.ttf`. The script downloads Bits'N'Picas 2.2.2,
verifies its checksum, converts the BDF, and sets the em to 9 px. Without that
last step the em would be 11 px (ascent + descent), and the glyphs would not land
on the pixel grid at size 9. So don't ship a TTF exported straight from the editor.

## Trying it in Besprited

Copy the TTF to Besprited's `data/fonts/` and point the font entry in
`data/skins/default/skin.xml` at it:

```xml
<font name="bepixeled-sans.ttf" size="9" />
```

The classic skin (`data/skins/classic/skin.xml`) has the same entry, and
`src/app/ui/skin/skin_theme.cpp` names Pixeloid Sans as the final fallback.

## License

[SIL Open Font License 1.1](LICENSE). Draw glyphs from scratch. If any are derived
from another font, that font's license and copyright notice have to be honoured.
