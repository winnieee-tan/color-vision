# color-vision — Real-Time Colour Accessibility Tool

An assistive color transformation prototype designed to help individuals with **Color Vision Deficiency (CVD)** distinguish critical color differences in visual media and digital interfaces.

> **Double Award Winner**: Awarded **1st Place for Best Innovation** and the **People's Choice Award** at the **Workday × CS++ Society Hackathon 2026**.

---

## Presentation, Videos & Demo Deck

**Direct Canva Presentation & Video Link**: [**canva.link/9z9g4qodt1cffcr**](https://canva.link/9z9g4qodt1cffcr)

---

## The Problem

Over **300 million people** worldwide live with Color Vision Deficiency (affecting 1 in 12 men and 1 in 200 women):

* **Protanopia**: Reduced sensitivity to red light, causing confusion between reds, greens, and browns.
* **Tritanopia**: Reduced sensitivity to blue light, causing difficulty distinguishing between blues and yellows.

In daily digital and physical environments, this causes real accessibility barriers:
* Critical UI status indicators (error vs. success states that rely purely on red vs. green).
* Traffic signals, warning signs, and transit route maps.
* Data visualizations, financial charts, and scientific plots.

Standard color-blind filters often apply a blanket color tint over the entire screen, which washes out natural lighting and destroys contextual contrast.

---

## The Solution: Daltonization

**ColorVision** uses the **Daltonization** method to selectively enhance contrast without washing out the entire image:

1. **LMS Cone Space Simulation**: Converts standard RGB colors into LMS cone response coordinates (Hunt-Pointer-Estevez model) to simulate how a person with Protanopia or Tritanopia perceives the scene.
2. **Error Calculation**: Calculates the lost color information vector:
   $$\text{Error} = \text{Original Image} - \text{Simulated Image}$$
3. **Contrast Redistribution**: Shifts the lost color difference into spectral channels that the viewer *can* clearly perceive (e.g. shifting red contrast into blue and luminance variations for protanopes).
4. **Context Preservation**: Retains natural background brightness, edge sharpness, and scene context.

---

## Repository Structure

```text
color-vision/
├── colorvision.py      # Core Daltonization & simulation script
├── requirements.txt    # Python dependencies (numpy, Pillow, matplotlib)
├── .gitignore          # Cache and output ignore rules
└── README.md           # Project documentation and Canva presentation links
```

---

## How to Run Locally

### 1. Requirements

Install dependencies using pip:

```bash
pip install -r requirements.txt
```

### 2. Run the Demo Comparison

Running `colorvision.py` generates a synthetic test chart and displays a 4-panel comparison (Original, Simulated, Daltonized Corrected, and Corrected Simulated):

```bash
python colorvision.py --demo
```

### 3. Correct an Image

To process a specific image for **Protanopia** (red-blindness):

```bash
python colorvision.py -i input.jpg -d protanopia -o corrected_protanopia.png
```

To process an image for **Tritanopia** (blue-blindness):

```bash
python colorvision.py -i input.jpg -d tritanopia -o corrected_tritanopia.png
```

---

## Future Direction: AR Smart Glasses

The long-term vision of ColorVision is ambient assistive technology:
* **AR Integration**: Deploying the color transformation pipeline onto **augmented reality smart glasses** (e.g., optical see-through displays).
* **Live Camera Stream Correction**: Wearers looking at traffic lights, charts, or signage receive subtle, real-time edge and contrast enhancements directly in their field of vision without feeling visually overwhelmed.

---

## Technology & Tools

* **Language**: Python 3.x
* **Core Libraries**: NumPy, Pillow (PIL), Matplotlib
* **Core Concepts**: LMS cone-response color space modeling, channel remapping, inclusive design, accessible user experience

---

## Hackathon Recognition

* **Best Innovation Award** — *Workday × CS++ Society Hackathon*  
  *Recognized by industry judges from Workday for technological ingenuity, technical feasibility, and social impact.*
* **People's Choice Award** — *Workday × CS++ Society Hackathon*  
  *Voted the community favorite project across all participating teams.*

---

## Author & Project Lead

**Winnie Tan**  
BSc in Data Science and Artificial Intelligence — Technological University Dublin (TU Dublin)  
* [LinkedIn Profile](https://www.linkedin.com/in/winnie-tan-3413183a6) · [GitHub Profile](https://github.com/winnieee-tan) · [Presentation Deck](https://canva.link/9z9g4qodt1cffcr)
