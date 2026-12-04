\version "2.24.0"
\header { tagline = ##f }
\score {
\new PianoStaff <<
  \new Staff = "canal1" {
    \clef treble
  \set Staff.midiInstrument = #"violin"
    \absolute {
      cis'4 des'4 fis'4 bes4
    }
  }
  \new Staff = "canal2" {
    \clef bass
  \set Staff.midiInstrument = #"acoustic bass"
    \absolute {
      r4 c4 g,4
    }
  }
>>
  \layout { }
  \midi { \tempo 4 = 110 }
}
