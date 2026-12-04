import os
import re
import shutil
import subprocess
import sys

from antlr4 import CommonTokenStream, FileStream
from lenguajeLexer import lenguajeLexer
from lenguajeParser import lenguajeParser
from lenguajeVisitor import lenguajeVisitor

try:
    import mido
    from mido import Message, MetaMessage, MidiFile, MidiTrack, bpm2tempo
except ImportError:
    mido = None


class ErrorBazilio(Exception):
    pass


INSTRUMENTOS_NOMBRE = {
    "piano": 0,
    "acoustic grand": 0,
    "bright piano": 1,
    "electric piano": 4,
    "marimba": 12,
    "organ": 19,
    "guitar": 24,
    "acoustic guitar": 24,
    "bass": 32,
    "acoustic bass": 32,
    "electric bass": 33,
    "violin": 40,
    "viola": 41,
    "cello": 42,
    "strings": 48,
    "trumpet": 56,
    "sax": 66,
    "saxophone": 66,
    "flute": 73,
}

INSTRUMENTOS_LILYPOND = {
    0: "acoustic grand",
    32: "acoustic bass",
    40: "violin",
    42: "cello",
    56: "trumpet",
    73: "flute",
}

SEMITONOS_BASE = {
    "c": 0,
    "d": 2,
    "e": 4,
    "f": 5,
    "g": 7,
    "a": 9,
    "b": 11,
}

LILYPOND_BASE = {
    "c": "c",
    "d": "d",
    "e": "e",
    "f": "f",
    "g": "g",
    "a": "a",
    "b": "b",
}

MIDI_MIN = 21  # A0
MIDI_MAX = 108  # C8


def analizar_nota(token_texto: str):
    texto = token_texto.strip()
    if re.search(r"[+\-*/]", texto):
        raise ErrorBazilio("Error: no se puede operar con una nota alterada")

    m = re.fullmatch(r"([A-Ga-g])([#b]?)(-?[0-9]+)?", texto)
    if not m:
        raise ErrorBazilio(f"Error: la nota {texto} no existe en el piano")

    letra = m.group(1).lower()
    alter = m.group(2)
    octava_str = m.group(3)

    if octava_str is None:
        raise ErrorBazilio(f"Error: la nota {texto} no existe en el piano")

    octava = int(octava_str)

    # Reglas de teclas inexistentes en el piano
    if alter == "#" and letra in ("e", "b"):
        raise ErrorBazilio(f"Error: la nota {texto} no existe en el piano")
    if alter == "b" and letra in ("c", "f"):
        raise ErrorBazilio(f"Error: la nota {texto} no existe en el piano")

    semitono_base = SEMITONOS_BASE[letra]
    delta = 1 if alter == "#" else (-1 if alter == "b" else 0)
    midi_num = (octava + 1) * 12 + semitono_base + delta

    if not (MIDI_MIN <= midi_num <= MIDI_MAX):
        raise ErrorBazilio(f"Error: la nota {texto} no existe en el piano")

    # LilyPond en notación inglesa/neerlandesa estándar: cis, ces, fis, bes, etc.
    ly_base = LILYPOND_BASE[letra]
    if alter == "#":
        ly_nota_sin_octava = f"{ly_base}is"
    elif alter == "b":
        ly_nota_sin_octava = "es" if letra == "e" else ("as" if letra == "a" else f"{ly_base}es")
    else:
        ly_nota_sin_octava = ly_base

    if octava == 3:
        sufijo = ""
    elif octava > 3:
        sufijo = "'" * (octava - 3)
    else:
        sufijo = "," * (3 - octava)

    ly_nota = f"{ly_nota_sin_octava}{sufijo}4"
    es_alterada = alter in ("#", "b")
    return midi_num, ly_nota, es_alterada


class InterpreteBazilio(lenguajeVisitor):
    def __init__(self):
        self.tempo = 120
        self.canal_actual = 1
        self.canales = {}
        self._asegurar_canal(1)

    def _asegurar_canal(self, num_canal: int):
        if num_canal not in self.canales:
            self.canales[num_canal] = {
                "clave": "sol",
                "instrumento": 0,
                "tiempo": 0,
                "eventos": [],
            }
        return self.canales[num_canal]

    def visitPrograma(self, ctx: lenguajeParser.ProgramaContext):
        for main_ctx in ctx.main():
            self.visit(main_ctx)
        return self

    def visitMain(self, ctx: lenguajeParser.MainContext):
        for inst_ctx in ctx.instruccion():
            self.visit(inst_ctx)
        return self

    def visitInstruccion(self, ctx: lenguajeParser.InstruccionContext):
        if ctx.INSTRUMENTO():
            if ctx.INT():
                prog = int(ctx.INT().getText())
                if not (0 <= prog <= 127):
                    raise ErrorBazilio("Error: instrumento desconocido")
                self._asegurar_canal(self.canal_actual)["instrumento"] = prog
            elif ctx.TEXTO():
                nombre = ctx.TEXTO().getText()[1:-1].strip().lower()
                if nombre not in INSTRUMENTOS_NOMBRE:
                    raise ErrorBazilio("Error: instrumento desconocido")
                self._asegurar_canal(self.canal_actual)["instrumento"] = INSTRUMENTOS_NOMBRE[nombre]
            return

        if ctx.TEMPO():
            bpm = int(ctx.INT().getText())
            if not (20 <= bpm <= 300):
                raise ErrorBazilio("Error: debe estar entre 20 y 300")
            self.tempo = bpm
            return

        if ctx.CANAL():
            num_canal = int(ctx.INT().getText())
            if not (1 <= num_canal <= 8):
                raise ErrorBazilio("Error: el canal debe estar entre 1 y 8")
            self.canal_actual = num_canal
            self._asegurar_canal(num_canal)
            return

        if ctx.CLAVE():
            clave = ctx.TEXTO().getText()[1:-1].strip().lower()
            if clave not in ("sol", "fa"):
                raise ErrorBazilio('Error: la clave debe ser "sol" o "fa"')
            self._asegurar_canal(self.canal_actual)["clave"] = clave
            return

        if ctx.SILENCIO():
            canal = self._asegurar_canal(self.canal_actual)
            canal["eventos"].append({
                "tipo": "silencio",
                "inicio": canal["tiempo"],
                "dur": 1,
            })
            canal["tiempo"] += 1
            return

        if ctx.NOTA():
            texto_nota = ctx.NOTA().getText()
            midi_num, ly_nota, _ = analizar_nota(texto_nota)
            canal = self._asegurar_canal(self.canal_actual)
            canal["eventos"].append({
                "tipo": "nota",
                "inicio": canal["tiempo"],
                "dur": 1,
                "midi": midi_num,
                "ly": ly_nota,
            })
            canal["tiempo"] += 1
            return


def construir_lilypond(interprete: InterpreteBazilio) -> str:
    canales_ordenados = sorted(interprete.canales.items(), key=lambda x: x[0])
    partes_staff = []

    for num_canal, datos in canales_ordenados:
        clave_ly = "treble" if datos["clave"] == "sol" else "bass"
        inst_num = datos["instrumento"]
        inst_ly = INSTRUMENTOS_LILYPOND.get(inst_num)

        eventos = sorted(datos["eventos"], key=lambda e: e["inicio"])
        tiempo_cursor = 0
        elementos_ly = []

        for ev in eventos:
            if ev["inicio"] > tiempo_cursor:
                elementos_ly.extend(["r4"] * (ev["inicio"] - tiempo_cursor))
                tiempo_cursor = ev["inicio"]

            if ev["tipo"] == "silencio":
                elementos_ly.extend(["r4"] * ev["dur"])
            elif ev["tipo"] == "nota":
                elementos_ly.append(ev["ly"])
            tiempo_cursor = ev["inicio"] + ev["dur"]

        if not elementos_ly:
            elementos_ly.append("r4")

        linea_inst = f'  \\set Staff.midiInstrument = #"{inst_ly}"\n' if inst_ly else ""
        cuerpo_notas = " ".join(elementos_ly)
        staff = (
            f'  \\new Staff = "canal{num_canal}" {{\n'
            f'    \\clef {clave_ly}\n'
            f'{linea_inst}'
            f'    \\absolute {{\n'
            f'      {cuerpo_notas}\n'
            f'    }}\n'
            f'  }}'
        )
        partes_staff.append(staff)

    if len(partes_staff) == 2:
        contenedor = "\\new PianoStaff <<\n" + "\n".join(partes_staff) + "\n>>"
    elif len(partes_staff) > 2:
        contenedor = "\\new StaffGroup <<\n" + "\n".join(partes_staff) + "\n>>"
    else:
        contenedor = partes_staff[0]

    return (
        '\\version "2.24.0"\n'
        '\\header { tagline = ##f }\n'
        '\\score {\n'
        f'{contenedor}\n'
        '  \\layout { }\n'
        f'  \\midi {{ \\tempo 4 = {interprete.tempo} }}\n'
        '}\n'
    )


def construir_midi(interprete: InterpreteBazilio, ruta_midi: str):
    if mido is None:
        return

    mid = MidiFile(type=1)
    ticks_por_negra = mid.ticks_per_beat

    # Pista 0: tempo
    pista_tempo = MidiTrack()
    mid.tracks.append(pista_tempo)
    pista_tempo.append(MetaMessage("set_tempo", tempo=bpm2tempo(interprete.tempo), time=0))
    pista_tempo.append(MetaMessage("end_of_track", time=0))

    canales_ordenados = sorted(interprete.canales.items(), key=lambda x: x[0])
    for idx_pista, (_, datos) in enumerate(canales_ordenados):
        canal_midi = idx_pista % 16
        pista = MidiTrack()
        mid.tracks.append(pista)
        pista.append(Message("program_change", channel=canal_midi, program=datos["instrumento"], time=0))

        eventos = sorted(datos["eventos"], key=lambda e: e["inicio"])
        tiempo_actual = 0

        for ev in eventos:
            inicio_ticks = ev["inicio"] * ticks_por_negra
            dur_ticks = ev["dur"] * ticks_por_negra
            delta_inicio = max(0, inicio_ticks - tiempo_actual)

            if ev["tipo"] == "nota":
                pista.append(Message("note_on", channel=canal_midi, note=ev["midi"], velocity=80, time=delta_inicio))
                pista.append(Message("note_off", channel=canal_midi, note=ev["midi"], velocity=0, time=dur_ticks))
                tiempo_actual = inicio_ticks + dur_ticks
            elif ev["tipo"] == "silencio":
                tiempo_actual = inicio_ticks + dur_ticks

        pista.append(MetaMessage("end_of_track", time=0))

    mid.save(ruta_midi)


def ejecutar_proyecto():
    nombre_cancion = sys.argv[1] if len(sys.argv) > 1 else "mi_cancion"
    os.makedirs("programa", exist_ok=True)

    archivo_bzl = os.path.join("programa", f"{nombre_cancion}.bzl")
    if not os.path.exists(archivo_bzl):
        archivo_bzl = f"{nombre_cancion}.bzl"

    if not os.path.exists(archivo_bzl):
        raise ErrorBazilio(f"No se encontró el archivo {archivo_bzl}")

    with open(archivo_bzl, "r", encoding="utf-8") as f:
        texto_raw = f.read().strip()

    # Si el usuario pega solo notas o instrucciones sueltas sin bloque Main |: ... :|,
    # lo envolvemos automáticamente para conservar la compatibilidad con tu formulario web.
    if "|:" not in texto_raw:
        lineas = [ln.strip() for ln in texto_raw.splitlines() if ln.strip()]
        cuerpo = "\n  ".join(lineas)
        texto_parsear = f"principal |:\n  {cuerpo}\n:|"
    else:
        texto_parsear = texto_raw

    archivo_temp = os.path.join("programa", f"_{nombre_cancion}_tmp.bzl")
    with open(archivo_temp, "w", encoding="utf-8") as f:
        f.write(texto_parsear)

    try:
        input_stream = FileStream(archivo_temp, encoding="utf-8")
        lexer = lenguajeLexer(input_stream)
        stream = CommonTokenStream(lexer)
        parser = lenguajeParser(stream)
        arbol = parser.programa()

        if parser.getNumberOfSyntaxErrors() > 0:
            raise ErrorBazilio("Error de sintaxis en el programa Bazilio")

        interprete = InterpreteBazilio()
        interprete.visit(arbol)
    finally:
        if os.path.exists(archivo_temp):
            os.remove(archivo_temp)

    ly_file = f"{nombre_cancion}.ly"
    midi_file = f"{nombre_cancion}.mid"
    wav_file = f"{nombre_cancion}.wav"
    mp3_file = f"{nombre_cancion}.mp3"

    codigo_ly = construir_lilypond(interprete)
    with open(ly_file, "w", encoding="utf-8") as f:
        f.write(codigo_ly)

    res_lily = subprocess.run(["lilypond", ly_file], capture_output=True, text=True)
    if res_lily.returncode != 0:
        raise ErrorBazilio(f"Error en LilyPond: {res_lily.stderr}")

    if mido is None:
        raise ErrorBazilio("Error: la librería 'mido' no está instalada para generar el MIDI")

    construir_midi(interprete, midi_file)

    if not os.path.exists(midi_file):
        raise ErrorBazilio(f"Error: no se generó el archivo MIDI {midi_file}")

    res_timidity = subprocess.run(
        ["timidity", midi_file, "-Ow", "-o", wav_file],
        capture_output=True,
        text=True,
    )
    if res_timidity.returncode != 0:
        raise ErrorBazilio(f"Error en TiMidity: {res_timidity.stderr or res_timidity.stdout}")

    res_ffmpeg = subprocess.run(
        ["ffmpeg", "-y", "-i", wav_file, "-codec:a", "libmp3lame", "-b:a", "128k", mp3_file],
        capture_output=True,
        text=True,
    )
    if res_ffmpeg.returncode != 0:
        raise ErrorBazilio(f"Error en FFmpeg: {res_ffmpeg.stderr or res_ffmpeg.stdout}")

    for ext in (".ly", ".mid", ".midi", ".wav", ".mp3", ".pdf"):
        archivo_local = f"{nombre_cancion}{ext}"
        if os.path.exists(archivo_local):
            shutil.move(archivo_local, os.path.join("programa", archivo_local))

    print("¡ÉXITO TOTAL! Archivos generados y movidos a programa/")


if __name__ == "__main__":
    try:
        ejecutar_proyecto()
    except ErrorBazilio as e:
        print(e, file=sys.stderr)
        sys.exit(1)