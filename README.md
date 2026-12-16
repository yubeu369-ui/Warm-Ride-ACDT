# Warm Ride (따숨라이드)

ACDT Project 2 · STDT × ACDT Grand Track A · Group A-1 G2 · Hanyang University

Warm Ride adapts a stationary bicycle with occupancy sensing, pedal-count LED feedback and hands-free Korean audio. Arduino UNO controls the physical inputs and indicators; Raspberry Pi 5 runs title-based Ridge regression to select up to two news items. The heating hardware is disabled in the final firmware pending independent temperature protection.

## Final release

The prepared source archive is designated `v1.0-final`. Its full device code, data, model, verification logs, and report are to be uploaded to this repository for educational assessment. The repository should be private or course-restricted before uploading team photographs, documents or the dataset. No unrestricted redistribution licence is asserted.

## Evaluation

On the chronological test set of 5,538 records, Ridge achieved 63.11% eligibility accuracy versus 53.90% for a fixed keyword comparator. Firmware verification includes 30 controlled cases, ten fault/recovery cases and 3,600 seconds of firmware-clock endurance. The latter is not physical-device wall-clock uptime.

See the full release archive for wiring, installation, run instructions, and reproducibility scripts.
