# aello-splice

Splice a 10-second B-roll clip into a HeyGen avatar video.

## Folder layout (on the VPS)

This repo lives in:
- /root/aello-splice  (code only)

Your working data lives outside git:
- /root/aello_splice/input_heygen/dealer_sample.mp4
- /root/aello_splice/broll/broll_master.mp4
- /root/aello_splice/output_final/
- /root/aello_splice/logs/

## Run

1) Ensure ffmpeg is installed:
   ffmpeg -version

2) Put files in:
   /root/aello_splice/input_heygen/dealer_sample.mp4
   /root/aello_splice/broll/broll_master.mp4

3) Run:
   python3 /root/aello-splice/splice.py

Output:
- /root/aello_splice/output_final/dealer_sample_spliced.mp4
