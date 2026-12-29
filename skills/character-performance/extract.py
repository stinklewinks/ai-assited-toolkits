"""Extract original frames and presentation times from a short reference take."""
import argparse, csv, json, subprocess
from pathlib import Path

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("video", type=Path)
    ap.add_argument("output", type=Path, help="New folder only")
    ap.add_argument("--every", type=int, default=1, help="Keep every Nth decoded frame")
    args = ap.parse_args()
    if args.every < 1 or not args.video.is_file():
        ap.error("Provide a video file and a positive sampling interval")
    src = str(args.video.resolve())
    data = subprocess.check_output(["ffprobe","-v","error","-select_streams","v:0",
        "-show_frames","-show_entries","frame=best_effort_timestamp_time","-of","json",src])
    frames = json.loads(data)["frames"]
    if not frames or any("best_effort_timestamp_time" not in x for x in frames):
        ap.error("Cannot verify presentation times")
    out = args.output.resolve()
    out.mkdir(parents=True, exist_ok=False)
    subprocess.run(["ffmpeg","-nostdin","-v","error","-n","-i",src,"-map","0:v:0",
        "-vf",f"select=not(mod(n\\,{args.every}))","-fps_mode","passthrough",
        "-start_number","0",str(out/"frame_%06d.png")],check=True)
    selected = list(range(0,len(frames),args.every))
    if len(list(out.glob("frame_*.png"))) != len(selected):
        raise RuntimeError("Frame count mismatch. Do not use this export.")
    with (out/"timestamps.csv").open("w",encoding="utf-8",newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["image","source_frame_zero_based","source_pts_seconds","elapsed_seconds"])
        for n,i in enumerate(selected):
            t = frames[i]["best_effort_timestamp_time"]
            writer.writerow([f"frame_{n:06d}.png",i,t,round(float(t)-float(frames[0]["best_effort_timestamp_time"]),6)])
    print(f"Verified {len(selected)} frames from {len(frames)} decoded frames")
if __name__ == "__main__":
    main()
