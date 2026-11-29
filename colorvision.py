"""
colorvision — Real-Time Colour Accessibility Tool
Workday x CS++ Hackathon Award-Winning Prototype

Simulates and corrects digital images for Color Vision Deficiency (CVD),
specifically Protanopia (red-blindness) and Tritanopia (blue-blindness),
using the Daltonization algorithm in LMS cone color space.
"""

import sys
import argparse
import numpy as np
from PIL import Image, ImageDraw
import matplotlib.pyplot as plt

# Transformation matrix: RGB to LMS (Hunt-Pointer-Estevez)
RGB_TO_LMS = np.array([
    [17.8824, 43.5161, 4.11935],
    [3.45565, 27.1554, 3.86714],
    [0.0299566, 0.184309, 1.46709]
], dtype=np.float64)

# Inverse matrix: LMS to RGB
LMS_TO_RGB = np.linalg.inv(RGB_TO_LMS)

# Simulation matrices in LMS space
# Protanopia: L cone deficiency (L is projected from M and S)
SIM_PROTANOPIA = np.array([
    [0.0, 2.02344, -2.52581],
    [0.0, 1.0, 0.0],
    [0.0, 0.0, 1.0]
], dtype=np.float64)

# Tritanopia: S cone deficiency (S is projected from L and M)
SIM_TRITANOPIA = np.array([
    [1.0, 0.0, 0.0],
    [0.0, 1.0, 0.0],
    [-0.395913, 0.801109, 0.0]
], dtype=np.float64)

# Daltonization error distribution matrices in RGB space
# Shift lost contrast into visible channels
DALTONIZE_PROTANOPIA = np.array([
    [0.0, 0.0, 0.0],
    [0.7, 1.0, 0.0],
    [0.7, 0.0, 1.0]
], dtype=np.float64)

DALTONIZE_TRITANOPIA = np.array([
    [1.0, 0.7, 0.0],
    [0.0, 1.0, 0.7],
    [0.0, 0.0, 0.0]
], dtype=np.float64)


def simulate_cvd(rgb_array, deficiency="protanopia"):
    """
    Simulate how an RGB image is perceived with Color Vision Deficiency.
    rgb_array: numpy array with shape (H, W, 3), values in range [0, 255].
    """
    rgb_norm = rgb_array.astype(np.float64) / 255.0
    sim_mat = SIM_PROTANOPIA if deficiency.lower() == "protanopia" else SIM_TRITANOPIA

    # RGB -> LMS
    lms = np.tensordot(rgb_norm, RGB_TO_LMS.T, axes=1)

    # Deficiency simulation in LMS
    lms_sim = np.tensordot(lms, sim_mat.T, axes=1)

    # LMS -> RGB
    rgb_sim = np.tensordot(lms_sim, LMS_TO_RGB.T, axes=1)

    rgb_sim = np.clip(rgb_sim, 0.0, 1.0)
    return (rgb_sim * 255.0).astype(np.uint8)


def daltonize(rgb_array, deficiency="protanopia"):
    """
    Apply Daltonization correction to improve contrast for color-blind viewers.
    rgb_array: numpy array with shape (H, W, 3), values in range [0, 255].
    """
    # 1. Simulate the deficiency
    simulated = simulate_cvd(rgb_array, deficiency)

    # 2. Compute lost color information vector (Error = Original - Simulated)
    err = (rgb_array.astype(np.float64) - simulated.astype(np.float64)) / 255.0

    # 3. Shift error into visible channels
    shift_mat = DALTONIZE_PROTANOPIA if deficiency.lower() == "protanopia" else DALTONIZE_TRITANOPIA
    correction = np.tensordot(err, shift_mat.T, axes=1)

    # 4. Add correction back to original image
    rgb_norm = rgb_array.astype(np.float64) / 255.0
    corrected = rgb_norm + correction

    corrected = np.clip(corrected, 0.0, 1.0)
    return (corrected * 255.0).astype(np.uint8)


def create_sample_chart():
    """
    Generate a synthetic test image with color-critical indicators
    (red, green, yellow, blue status circles and data bars).
    """
    img = Image.new("RGB", (600, 400), color=(248, 249, 250))
    draw = ImageDraw.Draw(img)

    # Header bar
    draw.rectangle([0, 0, 600, 60], fill=(30, 41, 59))
    draw.text((20, 22), "Accessibility Color Test Chart", fill=(255, 255, 255))

    # Red, Green, Yellow, Blue circles
    draw.ellipse([50, 100, 150, 200], fill=(220, 38, 38))
    draw.text((78, 215), "Critical (Red)", fill=(30, 41, 59))

    draw.ellipse([180, 100, 280, 200], fill=(22, 163, 74))
    draw.text((202, 215), "Normal (Green)", fill=(30, 41, 59))

    draw.ellipse([310, 100, 410, 200], fill=(234, 179, 8))
    draw.text((330, 215), "Warning (Yellow)", fill=(30, 41, 59))

    draw.ellipse([440, 100, 540, 200], fill=(37, 99, 235))
    draw.text((472, 215), "Info (Blue)", fill=(30, 41, 59))

    # Bar chart
    draw.rectangle([50, 270, 150, 360], fill=(220, 38, 38))
    draw.rectangle([180, 300, 280, 360], fill=(22, 163, 74))
    draw.rectangle([310, 250, 410, 360], fill=(234, 179, 8))
    draw.rectangle([440, 280, 540, 360], fill=(37, 99, 235))

    return img


def run_demo(deficiency="protanopia", save_path="comparison.png"):
    """
    Run full comparison: Original -> Simulated -> Daltonized -> Corrected Simulated.
    """
    print(f"Generating demo comparison for {deficiency.capitalize()}...")
    sample_img = create_sample_chart()
    original_arr = np.array(sample_img)

    simulated_original = simulate_cvd(original_arr, deficiency)
    corrected = daltonize(original_arr, deficiency)
    simulated_corrected = simulate_cvd(corrected, deficiency)

    fig, axes = plt.subplots(2, 2, figsize=(10, 7))

    axes[0, 0].imshow(original_arr)
    axes[0, 0].set_title("1. Original Image (Normal Vision)")
    axes[0, 0].axis("off")

    axes[0, 1].imshow(simulated_original)
    axes[0, 1].set_title(f"2. Original as seen by {deficiency.capitalize()} (Lost Contrast)")
    axes[0, 1].axis("off")

    axes[1, 0].imshow(corrected)
    axes[1, 0].set_title("3. ColorVision Daltonized (Corrected Image)")
    axes[1, 0].axis("off")

    axes[1, 1].imshow(simulated_corrected)
    axes[1, 1].set_title(f"4. Corrected as seen by {deficiency.capitalize()} (Restored Contrast)")
    axes[1, 1].axis("off")

    plt.suptitle(f"ColorVision Daltonization Comparison ({deficiency.capitalize()})", fontsize=14, fontweight="bold")
    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=150)
        print(f"Comparison chart saved to: {save_path}")

    plt.show()


def main():
    parser = argparse.ArgumentParser(description="colorvision: Real-time assistive color transformation tool.")
    parser.add_argument("-d", "--deficiency", choices=["protanopia", "tritanopia"], default="protanopia",
                        help="Deficiency type to process (default: protanopia)")
    parser.add_argument("-i", "--input", type=str, default=None,
                        help="Path to input image. If omitted, runs the synthetic demo comparison.")
    parser.add_argument("-o", "--output", type=str, default="output.png",
                        help="Path to save output image (default: output.png)")
    parser.add_argument("--demo", action="store_true",
                        help="Generate a 4-panel comparison visualization and display it.")

    args = parser.parse_args()

    if args.input is None or args.demo:
        run_demo(deficiency=args.deficiency, save_path="demo_comparison.png")
    else:
        try:
            img = Image.open(args.input).convert("RGB")
        except Exception as e:
            print(f"Error opening image '{args.input}': {e}", file=sys.stderr)
            sys.exit(1)

        arr = np.array(img)
        corrected = daltonize(arr, deficiency=args.deficiency)
        out_img = Image.fromarray(corrected)
        out_img.save(args.output)
        print(f"Successfully processed '{args.input}' for {args.deficiency}. Saved to '{args.output}'.")


if __name__ == "__main__":
    main()
