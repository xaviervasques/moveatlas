"""Catalogue by recording modality (v6, new): one row per modality code of
the registry (M1 to M12, labels from build_portal.py MODS), counting the
human-lane datasets of the catalogue that carry the code
(docs/registry_cells.csv, column modalities) and splitting them by
harmonization and access case (results/tables/S1_catalogue.csv).

A dataset carries several codes when it records several modalities, so
the rows do not sum to the number of datasets. Datasets outside the human
lanes (registry family "animal") and the excluded software row (absent from
S1) are not counted.

Outputs: results/tables/table1_modalities.csv and results/modalities_v6.json
(totals and the example identifiers quoted in the text)."""
import csv
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import common as c  # noqa: E402

LABELS = {  # build_portal.py MODS, with the plain-language reading used in the text
    "M1": ("Pose and video", "joint positions from video or motion capture"),
    "M2": ("Inertial (IMU)", "body-worn accelerometers, gyroscopes, magnetometers"),
    "M3": ("Plantar force", "insoles, force plates, pressure walkways"),
    "M4": ("Silhouette", "body contour from video segmentation"),
    "M5": ("Surface EMG", "muscle electrical activity at the skin"),
    "M6": ("EEG", "scalp electroencephalography"),
    "M7": ("LFP and ECoG", "intracranial field potentials, single units, intraoperative recordings"),
    "M8": ("Imaging", "MRI, functional MRI, other brain imaging"),
    "M9": ("Genetics", "variant and gene-panel resources"),
    "M10": ("Histology and transcriptomics", "tissue, cell and expression resources"),
    "M11": ("Voice and writing", "voice, handwriting, drawing and keystroke dynamics"),
    "M12": ("Clinical scales", "clinical, trial and rating-scale tables"),
}
CANONICAL = {"M1": "pose", "M2": "inertial", "M3": "force", "M4": "silhouette", "M5": "EMG", "M6": "EEG"}


def main():
    s1 = {r["Dataset"]: r for r in csv.DictReader(open(c.out("tables", "S1_catalogue.csv"), encoding="utf-8"))}
    codes = {}
    for r in csv.DictReader(open(c.up("registry_cells.csv"), encoding="utf-8")):
        if r["id"] not in s1 or r["family"] == "animal":
            continue
        codes[r["id"]] = sorted({x.strip() for x in r["modalities"].replace(";", "|").split("|") if x.strip()},
                                key=lambda m: int(m[1:]))
    # access case at release: the 14 deposits staged at the freeze count as hosted (all published since)
    STAGED = ["seizeit2", "ceti_age_kinematics", "cmu_mocap", "deepdance", "horst_gait_fullbody",
              "lencioni_gait_stairs", "moore_perturbed_gait", "notredame_noncyclic",
              "push_recovery_perturbations", "schreiber_moissenet_gait", "shida_pd_gait", "style100",
              "umons_taichi", "vanderzee_walking"]

    def case(d):
        return "hosted" if d in STAGED else s1[d]["Access case"]

    rows, examples = [], {}
    for m, (label, reading) in LABELS.items():
        ids = sorted(d for d, cs in codes.items() if m in cs)
        harm = [d for d in ids if s1[d]["Harmonized"] == "True"]
        hosted = [d for d in ids if case(d) == "hosted"]
        src_form = [d for d in hosted if s1[d]["Harmonized"] != "True"]
        rows.append({
            "Code": m, "Modality": label, "What it records": reading,
            "Canonical family": CANONICAL.get(m, "none (catalogued and indexed)"),
            "Catalogued": len(ids), "Harmonized": len(harm),
            "Deposited in source form": len(src_form),
            "Hosted": len(hosted),
            "Recipe": sum(1 for d in ids if case(d) == "recipe"),
            "Barrier": sum(1 for d in ids if case(d) == "barrier"),
        })
        examples[m] = {"all": ids, "harmonized": harm, "source_form": src_form}
    with open(c.out("tables", "table1_modalities.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    human = len(codes)
    no_canonical = sorted(d for d, cs in codes.items() if not any(x in CANONICAL for x in cs))
    out = {
        "human_lane_datasets": human,
        "with_canonical_modality": human - len(no_canonical),
        "only_noncanonical_modalities": len(no_canonical),
        "only_noncanonical_ids": no_canonical,
        "mixed_canonical_and_noncanonical": sorted(
            d for d, cs in codes.items()
            if any(x in CANONICAL for x in cs) and any(x not in CANONICAL for x in cs)),
        "rows": rows, "examples": examples,
    }
    json.dump(out, open(c.out("modalities_v6.json"), "w"), indent=1)
    for r in rows:
        print(f'{r["Code"]:4s} {r["Modality"]:30s} cat {r["Catalogued"]:3d} harm {r["Harmonized"]:3d} '
              f'src {r["Deposited in source form"]:2d} host {r["Hosted"]:3d} rec {r["Recipe"]:3d} bar {r["Barrier"]:3d}')
    print("human-lane datasets", human, "only non-canonical modalities", len(no_canonical))


if __name__ == "__main__":
    main()
