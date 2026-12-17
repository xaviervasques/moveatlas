# Privacy and licence checks before a release

Nothing is published before it passes these checks. They are applied twice: by a person
who reads this list, and by a script (`release_lint.py`). Both must pass.

## 1. What is never published

- Video of a patient, from any source.
- An image in which a patient remains visible, including segmentation overlays
  (`*_sam3_overlay.mp4`, `*_sam3_sidebyside.mp4`).
- Data from a source whose licence does not allow redistribution, or allows it only
  without modification.
- Identifiers: names, dates of birth, addresses, faces, voices, hospital numbers.
  Subject identifiers in a release are MoveAtlas pseudonyms.
- Credentials of any kind.

## 2. What can be published

- For CODY: keypoints, labels per frame, segmentation masks without any image
  (`*_sam3_mask.mp4`) and time series (`*_sam3_timeseries.xlsx`); raw video of the
  control participants only.
- Harmonized records of the sources that allow redistribution, each under the licence of
  its source and with its citation (`moveatlas/data/zenodo_records.json` lists them).
- Documentation, contracts, scripts, manifests and checksums.

## 3. The checks, in order

1. **Files.** A release is built from a list of allowed patterns. Any file that matches
   none is refused, and a person reads the list of refused files.
2. **CODY files.** Only the allowed suffixes; the number of masks equals the number of
   time series for each subject.
3. **Licence.** Every dataset in the release has a row of `docs/license_matrix.csv` that
   allows redistribution. Other datasets have no data file in the release.
4. **Content.** Files of each kind are opened and looked at. A mask that shows a face
   fails the whole check.
5. **Metadata.** Creation metadata is removed from media; column names carry no hospital
   identifier.
6. **Checksums.** The release ships a SHA-256 manifest, verified again at the end.
7. **Sign-off.** The maintainer reads the report before any upload.

When there is a doubt about a file, it stays out and the doubt is written on the data
card: a file can be added later, but it cannot be taken back.
