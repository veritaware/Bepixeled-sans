# Bepixeled Sans

Bepixeled is a 9-px sans-serif retro pixel typeface inspired by the visual language of
classic arcade games and early computer interfaces.

The font has been created to be used as main UI font in
[Besprited](https://github.com/veritaware/Besprited).

![Screenshot](doc/screenshot.png)

![Screenshot 2](doc/screenshot2.png)

## Character coverage

| Script                    | Unicode range |
|---------------------------|---------------|
| Basic Latin               | U+0020–U+007E |
| Latin-1 Supplement        | U+00A0–U+00FF |
| Latin Extended-A          | U+0100–U+017F |
| Greek and Coptic          | U+0391–U+03CB |
| Cyrillic                  | U+0400–U+0465 |
| General punctuation       | U+2010–U+204E |
| Super-/Sub-script         | U+2070–U+208E |
| + Some additional symbols | U+20A0–U+232A |

## Metrics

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

## Editing

Use [Bits'N'Picas](https://github.com/kreativekorp/bitsnpicas), which edits glyphs
on a pixel grid and reads and writes KBITX:

```sh
./build.py                          # downloads tools/BitsNPicas.jar on first run
java -jar tools/BitsNPicas.jar      # open the editor, then File > Open
```

Save back as KBITX and review the diff before committing. Bits'N'Picas rewrites
the header on save (for example `SIZE` becomes 11 and glyphs are renamed to
`U+xxxx`), which is harmless to the build. `FONT_ASCENT` must stay 9 and
`FONT_DESCENT` 2.

## Building

Requires Python 3.8+ and Java (tested with OpenJDK 11).

```sh
./build.py
```

The output is `build/bepixeled-sans.ttf`. The script downloads Bits'N'Picas 2.2.2,
verifies its checksum, converts the KBITX, and sets the em to 9 px. Without that
last step the em would be 11 px (ascent + descent), and the glyphs would not land
on the pixel grid at size 9.
