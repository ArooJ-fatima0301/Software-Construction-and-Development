"""Part G: runs the original and modular versions on the same inputs and compares output."""
import subprocess

CASES = {
    "Normal (75, 82, 68)": "Ali\n75\n82\n68\n",
    "Boundary (50, 60, 70 -> avg 60)": "Sara\n50\n60\n70\n",
    "Boundary (80, 80, 80 -> avg 80)": "Hina\n80\n80\n80\n",
    "Invalid -5 then 105 then valid": "Omar\n-5\n70\n105\n60\n80\n",
    "Second student (40, 45, 30)": "Bilal\n40\n45\n30\n",
}


def run(script, text):
    return subprocess.run(["python3", script], input=text, capture_output=True, text=True).stdout


for label, text in CASES.items():
    old, new = run("original_monolith.py", text), run("main.py", text)
    print(f"=== {label}: {'SAME OUTPUT' if old == new else 'DIFFERENT'}")
    print(new)
