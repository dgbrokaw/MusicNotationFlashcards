# About
This project allows you to create flashcards with music notation on one side and text on the other. All notation is displayed in a piano stave system, with treble clef and bass clef. The music notation is created with the [LilyPond engraving program](https://lilypond.org/index.html).

# Requirements & Setup
- [Python 3](https://www.python.org/downloads/)
- [LilyPond](https://lilypond.org/download.html)

You will have to change the `lilypondLocation` variable in `flashcards.py` to point to your LilyPond executable. LilyPond 2.24.4 is used, but you can change the version in `flashcards.py`.

This project is set up to run in Windows. To work in Unix systems, you'll have to at least change the file paths to use forward slashes instead of backslashes.

# Adding Cards & Customization

Each line in `flashcards.txt` is a card, written in the format **`<treble clef>:<bass clef>:<answer text>`**.

The values given for the treble and bass clefs are put directly into a LilyPond score, so whatever you can do in LilyPond you can (theoretically) put on a flashcard.

I have started by making cards for notes on the ledger lines. After that, there are a few examples of other things you can do.

You can change the number of rows and columns with numberOfColumns and numberOfRows. The font size will shrink if you add more rows, but not if you add columns. And, there is no text-wrapping behavior. So, it's probably not a good idea to add columns, but you can reduce it to two columns if you want to have longer text in the answer.

# Output

It creates a lot of files (one for each flashcard) during execution: lilypond files in `intermediate\` and SVG files in the top-level folder. I haven't figured out how to get the lilypond output to go into the intermediate folder.

The final outputs for printing are called `page-<#>-front.svg` and `page-<#>-answers.svg`.

# Printing Recommendations

Open the SVG outputs `page-<#>-front.svg` and `page-<#>-answers.svg` in a web browser and use the print function. Click "more settings" and choose "A4" for the paper size and "actual size" for the scale. You can also change the margin. I'm not sure what the best margin will be. I ran out of ink when coding this, so I haven't tested it completely yet.

I recommend either printing each sheet separately and glueing them onto index cards, or printing them double-sided on card stock for paper that won't be see-though. You'll have to manually flip the paper with the latter option (flip on long edge). The answers are reversed so that printing double-sided works, so if you print one-sided you'll have to remember to not get your answers mixed up.