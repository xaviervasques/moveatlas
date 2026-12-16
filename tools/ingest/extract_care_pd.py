#!/usr/bin/env python3
"""
CARE-PD extraction: canonicalized SMPL rotations -> 3D joint positions.

Reads the *_canonical.pkl files (already oriented in a shared frame), runs the
SMPL body model, and writes for each walk the 24 SMPL joint positions over time,
plus fps and the UPDRS_GAIT label, as one pickle per cohort + a CSV manifest.

Run inside the 'smpl' env (numpy<1.24, torch, smplx, chumpy).

Usage:
    python extract_care_pd.py \
        --model body_models \
        --input  datasets/pose/care_pd/raw/Canonicalized_SMPL_pickles \
        --output datasets/pose/care_pd/processed \
        --cohort 3DGait            # optional; otherwise all cohorts
"""

import argparse
import csv
import glob
import json
import os
import pickle

import numpy as np
import torch
import smplx
from tqdm import tqdm

# 24 SMPL joints, in model order. Reference for the mapping to the canonical
# skeleton (Phase 1).
SMPL_JOINT_NAMES = [
    "pelvis", "left_hip", "right_hip", "spine1", "left_knee", "right_knee",
    "spine2", "left_ankle", "right_ankle", "spine3", "left_foot", "right_foot",
    "neck", "left_collar", "right_collar", "head", "left_shoulder",
    "right_shoulder", "left_elbow", "right_elbow", "left_wrist", "right_wrist",
    "left_hand", "right_hand",
]


def load_model(model_path: str, device: str):
    model = smplx.create(
        model_path=model_path,
        model_type="smpl",
        gender="neutral",
        num_betas=10,
        batch_size=1,
    ).to(device)
    model.eval()
    return model


@torch.no_grad()
def walk_to_joints(model, pose, trans, beta, device, chunk=512):
    T = pose.shape[0]
    betas = torch.from_numpy(beta.reshape(1, 10)).float().to(device)
    out = []
    for s in range(0, T, chunk):
        p = torch.from_numpy(pose[s:s + chunk]).float().to(device)
        tr = torch.from_numpy(trans[s:s + chunk]).float().to(device)
        b = p.shape[0]
        res = model(
            global_orient=p[:, :3],
            body_pose=p[:, 3:72],
            betas=betas.expand(b, -1),
            transl=tr,
            pose2rot=True,
        )
        out.append(res.joints[:, :24, :].cpu().numpy())
    return np.concatenate(out, axis=0).astype(np.float32)


def process_cohort(model, pkl_path, out_dir, device, manifest_rows):
    cohort = os.path.basename(pkl_path).replace("_canonical.pkl", "")
    data = pickle.load(open(pkl_path, "rb"))
    result = {}
    for subj, walks in tqdm(data.items(), desc=cohort, unit="suj"):
        result[subj] = {}
        for wid, rec in walks.items():
            pose = np.asarray(rec["pose"], dtype=np.float32)
            trans = np.asarray(rec["trans"], dtype=np.float32)
            beta = np.asarray(rec["beta"], dtype=np.float32).reshape(-1)[:10]
            joints3d = walk_to_joints(model, pose, trans, beta, device)
            result[subj][wid] = {
                "joints3d": joints3d,
                "fps": rec["fps"],
                "UPDRS_GAIT": rec["UPDRS_GAIT"],
                "medication": rec["medication"],
                "other": rec["other"],
            }
            manifest_rows.append([cohort, subj, wid, joints3d.shape[0],
                                  rec["fps"], rec["UPDRS_GAIT"]])
    out_path = os.path.join(out_dir, f"{cohort}_positions.pkl")
    pickle.dump(result, open(out_path, "wb"))
    return out_path


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default="body_models")
    ap.add_argument("--input", default="datasets/pose/care_pd/raw/Canonicalized_SMPL_pickles")
    ap.add_argument("--output", default="datasets/pose/care_pd/processed")
    ap.add_argument("--cohort", default=None)
    ap.add_argument("--device", default="cpu")
    args = ap.parse_args()

    os.makedirs(args.output, exist_ok=True)
    device = args.device if (args.device == "cpu" or torch.cuda.is_available()) else "cpu"
    print(f"Device: {device}")

    model = load_model(args.model, device)

    if args.cohort:
        pkls = [os.path.join(args.input, f"{args.cohort}_canonical.pkl")]
    else:
        pkls = sorted(glob.glob(os.path.join(args.input, "*_canonical.pkl")))
    print(f"{len(pkls)} cohort(s) to process.")

    manifest_rows = []
    for pkl_path in pkls:
        out_path = process_cohort(model, pkl_path, args.output, device, manifest_rows)
        print(f"  wrote: {out_path}")

    with open(os.path.join(args.output, "manifest.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["cohort", "subject", "walk", "n_frames", "fps", "UPDRS_GAIT"])
        w.writerows(manifest_rows)
    json.dump(SMPL_JOINT_NAMES,
              open(os.path.join(args.output, "smpl_joint_names.json"), "w"),
              indent=2)

    print(f"\nDone. {len(manifest_rows)} walks converted.")
    print(f"Positions in: {args.output}")


if __name__ == "__main__":
    main()
