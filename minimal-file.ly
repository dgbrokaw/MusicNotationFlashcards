\version "2.24.4"

\score {
  \new PianoStaff
  <<
    \new Staff = "upper"  \relative c'' { \clef treble c }
    \new Staff = "lower"  \relative c { \clef bass r }
  >>
}