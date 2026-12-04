\version "2.24.0"
\header { tagline = ##f }
\score {
\new PianoStaff <<
  \new Staff = "canal1" {
    \clef treble
  \set Staff.midiInstrument = #"acoustic grand"
    \absolute {
      c'4 e'4 g'4 a'4 g'4 fis'4 g'4 r4 e'4 gis'4 b'4 c''4 b'4 a'4 g'4 r4
    }
  }
  \new Staff = "canal2" {
    \clef bass
  \set Staff.midiInstrument = #"acoustic grand"
    \absolute {
      c4 g,4 c4 f,4 g,4 d4 g,4 r4 e,4 b,4 e4 a,4 d4 g,4 c4 r4
    }
  }
>>
  \layout { }
  \midi { \tempo 4 = 100 }
}
