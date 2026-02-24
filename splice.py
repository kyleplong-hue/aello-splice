import subprocess
from pathlib import Path

# ---- SET THESE ONCE AFTER YOU VERIFY TIMING ----
SPLICE_START = 6.0    # seconds (adjust after sample review)
SPLICE_END   = 16.0   # seconds (start + 10s)

PROJECT = Path(__file__).resolve().parent

# NOTE: your actual working folders are in /root/aello_splice
# We reference them explicitly so you can keep data outside git.
WORKDIR = Path("/root/aello_splice")
INPUT_DIR  = WORKDIR / "input_heygen"
BROLL_PATH = WORKDIR / "broll" / "broll_master.mp4"
OUTPUT_DIR = WORKDIR / "output_final"
LOGS_DIR   = WORKDIR / "logs"

OUTPUT_DIR.mkdir(exist_ok=True, parents=True)
LOGS_DIR.mkdir(exist_ok=True, parents=True)

def run(cmd, log_path: Path):
    log_path.parent.mkdir(exist_ok=True, parents=True)
    with log_path.open("a", encoding="utf-8") as f:
        f.write("\n" + "="*80 + "\n")
        f.write("CMD: " + " ".join(cmd) + "\n")
    print("\nRunning:\n", " ".join(cmd))
    subprocess.run(cmd, check=True)

def splice_one(input_path: Path, output_path: Path):
    """
    Replace ONLY the video layer between SPLICE_START and SPLICE_END with b-roll.
    Keep the original full audio from the HeyGen video.
    """
    dur = SPLICE_END - SPLICE_START
    if dur <= 0:
        raise ValueError("SPLICE_END must be greater than SPLICE_START")

    filter_complex = (
        f"[0:v]trim=0:{SPLICE_START},setpts=PTS-STARTPTS[v1];"
        f"[1:v]trim=0:{dur},setpts=PTS-STARTPTS[v2];"
        f"[0:v]trim={SPLICE_END},setpts=PTS-STARTPTS[v3];"
        f"[v1][v2][v3]concat=n=3:v=1:a=0[vout]"
    )

    log_path = LOGS_DIR / f"{input_path.stem}.log"

    cmd = [
        "ffmpeg", "-y",
        "-i", str(input_path),
        "-i", str(BROLL_PATH),
        "-filter_complex", filter_complex,
        "-map", "[vout]",
        "-map", "0:a",
        "-c:v", "libx264",
        "-preset", "veryfast",
        "-crf", "18",
        "-c:a", "aac",
        "-b:a", "192k",
        str(output_path)
    ]
    run(cmd, log_path)

def main():
    sample = INPUT_DIR / "dealer_sample.mp4"
    if not sample.exists():
        raise FileNotFoundError(f"Missing: {sample}")
    if not BROLL_PATH.exists():
        raise FileNotFoundError(f"Missing: {BROLL_PATH}")

    out = OUTPUT_DIR / "dealer_sample_spliced.mp4"
    splice_one(sample, out)
    print("\n✅ Done:", out)

if __name__ == "__main__":
    main()
