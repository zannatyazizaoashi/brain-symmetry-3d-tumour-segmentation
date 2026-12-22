# Learning When to Trust Brain Symmetry for 3D Tumour Segmentation

**Zannaty Aziza**

Solo undergraduate thesis for the B.Sc. in Computer Science at BRAC University,
September 2026. Supervisor: Zayed Humayun.

## Read the thesis

**[Open the thesis PDF](Zannaty_Aziza_Thesis.pdf)**

I was the sole student researcher and author under faculty supervision. My work
covered the literature review, research design, data preparation, model
implementation, experiments, evaluation, analysis and thesis writing.

The study investigates self-supervised representation learning through a
joint-embedding predictive architecture and anatomical symmetry for multimodal
3D brain tumour segmentation. It evaluates separate masking and loss components
on BraTS 2021, with regional segmentation metrics, patient-level uncertainty
analysis and failure-case investigation.

## Public copy

This PDF contains 115 pages. The declaration and approval pages containing
handwritten signatures were omitted from the original 117-page report for public
sharing. Technical chapters, results and references are retained. The original
local document is preserved.

This is an academic thesis. See the report for its experimental protocols,
limitations and acknowledgements.

## Interactive evaluation

1. Select **Code → Download ZIP** and extract the entire folder.
2. Open **Thesis-Demo.html** in a browser. It runs offline.
3. To recalculate the scores with Python 3.9 or newer, double-click **Run-Thesis.cmd** on Windows or run `python ThesisDemo.py` from this directory. Run `python ThesisDemo.py --check` for terminal output only.

Choose internal test or validation to compare six thesis configurations. The follow-up view covers four exploratory validation runs. Select Small enhancing tumours there to inspect the 31 smallest positive cases (up to 5,789 reference voxels). The PDF links use the public copy's page numbers.

The included CSV contains sums of per-case Dice scores. The script divides each regional sum by its cohort size and averages the three regional means equally. The small subgroup uses its own denominator. Patient-level records, MRI volumes and trained weights stay private. This demo evaluates saved results. New MRI segmentation requires a trained model and preprocessing pipeline.

The follow-up runs are separate from the submitted thesis. Results reflect one training seed. Green indicates the largest observed value within a view and conveys no significance test.
