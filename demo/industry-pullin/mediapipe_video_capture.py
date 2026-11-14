#!/usr/bin/env python3
"""DG MOCAP DEMO 1/2 — capture.
MediaPipe PoseLandmarker (VIDEO mode) on the owner's video reference:
  ~/workspace/your_files/scarlett-lambada-mocap-front.mp4 (320x320, 24fps, 3.0s)
Outputs demo/mocap_scarlett_front_landmarks.json:
  per frame: 33 BlazePose landmarks, image-normalized (x,y) + world (x,y,z metres),
  detection flag, timestamp. No upload, no credits — MediaPipe runs on-device (Apache 2.0).
Models on disk: ~/workspace/_cut001r-v4-20261111/mp-models/pose_landmarker_lite.task
"""
import json, os, sys
import cv2
import numpy as np
import mediapipe as mp
from mediapipe.tasks import python as mp_tasks
from mediapipe.tasks.python import vision

VIDEO = "/home/hatch/workspace/your_files/scarlett-lambada-mocap-front.mp4"
MODEL = "/home/hatch/workspace/_cut001r-v4-20261111/mp-models/pose_landmarker_lite.task"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   "mocap_scarlett_front_landmarks.json")

def main():
    cap = cv2.VideoCapture(VIDEO)
    if not cap.isOpened():
        raise SystemExit("cannot open " + VIDEO)
    fps = cap.get(cv2.CAP_PROP_FPS) or 24.0
    n_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT) or 0)
    w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    print(f"DG-MOCAP video={VIDEO} fps={fps} frames={n_frames} {w}x{h}", flush=True)

    options = vision.PoseLandmarkerOptions(
        base_options=mp_tasks.BaseOptions(model_asset_path=MODEL),
        running_mode=vision.RunningMode.VIDEO,
        num_poses=1,
        min_pose_detection_confidence=0.5,
        min_pose_presence_confidence=0.5,
        min_tracking_confidence=0.5,
    )
    landmarker = vision.PoseLandmarker.create_from_options(options)

    frames = []
    idx = 0
    detected = 0
    while True:
        ok, bgr = cap.read()
        if not ok:
            break
        rgb = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)
        mp_img = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)
        ts_us = int(idx * (1_000_000 / fps))
        res = landmarker.detect_for_video(mp_img, ts_us)
        rec = {"frame": idx, "timestamp_us": ts_us, "detected": False,
               "landmarks": None, "world": None}
        if res.pose_landmarks:
            lm = res.pose_landmarks[0]
            wl = res.pose_world_landmarks[0] if res.pose_world_landmarks else None
            rec["detected"] = True
            detected += 1
            rec["landmarks"] = [[p.x, p.y, p.z, p.presence] for p in lm]
            rec["world"] = [[p.x, p.y, p.z, p.presence] for p in wl] if wl else None
        frames.append(rec)
        idx += 1
    cap.release()
    landmarker.close()

    out = {"source": VIDEO, "fps": fps, "width": w, "height": h,
           "frames_total": len(frames), "frames_detected": detected,
           "detection_rate": detected / max(len(frames), 1),
           "model": MODEL, "frames": frames}
    with open(OUT, "w") as f:
        json.dump(out, f)
    print(f"DG-MOCAP detected {detected}/{len(frames)} frames "
          f"({100.0 * detected / max(len(frames), 1):.1f}%) -> {OUT}", flush=True)

if __name__ == "__main__":
    main()
