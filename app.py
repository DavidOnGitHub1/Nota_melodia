import os
import subprocess
import time
from flask import Flask, render_template, request, send_from_directory, redirect, url_for

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROGRAMA_DIR = os.path.join(BASE_DIR, "programa")


def limpiar_archivos_antiguos(max_edad_segundos=600):
    os.makedirs(PROGRAMA_DIR, exist_ok=True)
    ahora = time.time()
    for nombre in os.listdir(PROGRAMA_DIR):
        ruta = os.path.join(PROGRAMA_DIR, nombre)
        if os.path.isfile(ruta):
            if ahora - os.path.getmtime(ruta) > max_edad_segundos:
                try:
                    os.remove(ruta)
                except OSError:
                    pass


@app.route("/")
def index():
    limpiar_archivos_antiguos()
    return render_template(
        "index.html",
        audio_file=None,
        pdf_file=None,
        notes="",
        error_msg=None,
    )


@app.route("/generate", methods=["GET", "POST"])
def generate():
    if request.method == "POST":
        limpiar_archivos_antiguos()

        raw_song_name = request.form.get("song_name", "melodia").strip() or "melodia"
        safe_base = "".join(c if c.isalnum() or c in ("_", "-") else "_" for c in raw_song_name)
        song_name = f"{safe_base}_{int(time.time())}"
        raw_notes = request.form.get("notes", "")

        os.makedirs(PROGRAMA_DIR, exist_ok=True)
        bzl_path = os.path.join(PROGRAMA_DIR, f"{song_name}.bzl")
        with open(bzl_path, "w", encoding="utf-8") as f:
            f.write(raw_notes)

        error_msg = None
        try:
            subprocess.run(
                ["python3", "main.py", song_name],
                check=True,
                capture_output=True,
                text=True,
            )
        except subprocess.CalledProcessError as e:
            detalle = (e.stderr or e.stdout or str(e)).strip()
            error_msg = f"Error al ejecutar el compilador: {detalle}"
            print(error_msg)

        audio_path = os.path.join(PROGRAMA_DIR, f"{song_name}.mp3")
        pdf_path = os.path.join(PROGRAMA_DIR, f"{song_name}.pdf")

        audio_filename = f"{song_name}.mp3" if os.path.exists(audio_path) else None
        pdf_filename = f"{song_name}.pdf" if os.path.exists(pdf_path) else None

        return render_template(
            "index.html",
            audio_file=audio_filename,
            pdf_file=pdf_filename,
            notes=raw_notes,
            error_msg=error_msg,
        )

    return redirect(url_for("index"))


@app.route("/download/<filename>")
def download_file(filename):
    safe_name = os.path.basename(filename)
    return send_from_directory(PROGRAMA_DIR, safe_name)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port, debug=True)