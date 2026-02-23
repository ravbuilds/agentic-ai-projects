from loaders.pdf_loader import load_pdf
from processing.chunker import chunk_text
from pipeline.podcast_generator import generate_script
from audio.elevenlabs_client import text_to_speech

def run(pdf_path):
    print("Extracting PDF...")
    text = load_pdf(pdf_path)

    print("Chunking...")
    chunks = chunk_text(text)

    print("Generating podcast script...")
    script = generate_script(chunks)

    print("Generating audio...")
    audio_file = text_to_speech(script)

    print(f"Podcast created: {audio_file}")

if __name__ == "__main__":
    run("sample.pdf")