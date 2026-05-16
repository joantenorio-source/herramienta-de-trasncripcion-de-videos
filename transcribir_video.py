"""
transcribir_video.py
--------------------
Transcribe videos largos (clases, reuniones, etc.) a texto usando Whisper de OpenAI.
Funciona 100% offline, sin límite de duración.

USO:
    python transcribir_video.py                        # te pregunta el archivo
    python transcribir_video.py mi_clase.mp4           # directo
    python transcribir_video.py mi_clase.mp4 --modelo large  # más preciso
"""

import sys
import os
import time
import argparse

os.environ["PATH"] += r";C:\Users\user\Downloads\ffmpeg-8.1.1-essentials_build\ffmpeg-8.1.1-essentials_build\bin"

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

def instalar_dependencias():
    print("📦 Instalando dependencias (solo la primera vez)...")
    os.system(f"{sys.executable} -m pip install openai-whisper -q")
    print("✅ Listo\n")

def formatear_tiempo(segundos):
    h = int(segundos // 3600)
    m = int((segundos % 3600) // 60)
    s = int(segundos % 60)
    return f"{h:02d}:{m:02d}:{s:02d}"

def transcribir(ruta_video, modelo="base", idioma="es", con_timestamps=True):
    try:
        import whisper
    except ImportError:
        instalar_dependencias()
        import whisper

    if not os.path.exists(ruta_video):
        print(f"❌ No se encontró el archivo: {ruta_video}")
        sys.exit(1)

    nombre_base = os.path.splitext(os.path.basename(ruta_video))[0]
    archivo_salida = os.path.join(SCRIPT_DIR, f"{nombre_base}_transcripcion.txt")

    print(f"\n🎬 Archivo  : {ruta_video}")
    print(f"🤖 Modelo   : {modelo}")
    print(f"🌐 Idioma   : {idioma}")
    print(f"📄 Salida   : {archivo_salida}")
    print("\n⏳ Cargando modelo Whisper (primera vez puede tardar unos minutos)...")

    inicio = time.time()
    modelo_whisper = whisper.load_model(modelo)

    print("🔊 Transcribiendo... (para videos de 3 horas puede tardar 10-30 min)")
    print("   No cierres esta ventana.\n")

    resultado = modelo_whisper.transcribe(
        ruta_video,
        language=idioma,
        verbose=False,
        fp16=False
    )

    duracion = time.time() - inicio

    with open(archivo_salida, "w", encoding="utf-8") as f:
        f.write(f"TRANSCRIPCIÓN: {os.path.basename(ruta_video)}\n")
        f.write("=" * 60 + "\n\n")
        if con_timestamps:
            for segmento in resultado["segments"]:
                tiempo = formatear_tiempo(segmento["start"])
                texto = segmento["text"].strip()
                f.write(f"[{tiempo}] {texto}\n")
        else:
            f.write(resultado["text"])

    print(f"✅ ¡Transcripción completada en {formatear_tiempo(duracion)}!")
    print(f"📄 Archivo guardado: {archivo_salida}\n")

    print("--- PREVIEW (primeras líneas) ---")
    with open(archivo_salida, "r", encoding="utf-8") as f:
        for linea in f.readlines()[:15]:
            print(linea, end="")
    print("\n" + "-" * 35)

    return archivo_salida


def main():
    parser = argparse.ArgumentParser(description="Transcribe videos a texto usando Whisper")
    parser.add_argument("video", nargs="?", help="Ruta al archivo de video")
    parser.add_argument("--modelo", default="base", choices=["tiny", "base", "small", "medium", "large"])
    parser.add_argument("--idioma", default="es")
    parser.add_argument("--sin-timestamps", action="store_true")

    args = parser.parse_args()

    print("=" * 50)
    print("   🎙️  TRANSCRIPTOR DE VIDEO A TEXTO")
    print("   Powered by OpenAI Whisper (100% local)")
    print("=" * 50)

    ruta_video = args.video
    if not ruta_video:
        ruta_video = input("\n📁 Arrastra el video aquí o escribe la ruta: ").strip().strip('"')

    transcribir(
        ruta_video=ruta_video,
        modelo=args.modelo,
        idioma=args.idioma,
        con_timestamps=not args.sin_timestamps
    )

if __name__ == "__main__":
    main()C:\Users\user\Downloads\Laboratorio 9 - 07 Cards y Font Awesome.webm