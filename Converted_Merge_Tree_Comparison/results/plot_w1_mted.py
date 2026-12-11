"""
Reads the saved results (nothing is run again):
    after_comted_to_cpp/w1/CO.txt  ->  after_comted_to_cpp/CO-MTED.png
    after_cwmted_to_cpp/w1/CW.txt  ->  after_cwmted_to_cpp/CW-MTED.png
    root Java baseline, test(W1)/results/after_jar_to_java:
        w1/CO.txt  ->  CO-MTED.png
        w1/CW.txt  ->  CW-MTED.png

Usage (from any folder):
    python plot_w1_mted.py
"""
import os

import matplotlib
matplotlib.use("Agg")  # write files only, no window
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))  # Converted_Merge_Tree_Comparison/results
JAVA = os.path.join(HERE, "..", "..", "test(W1)", "results", "after_jar_to_java")  # root Java results

PLOTS = [
    # (results folder, distance file, program name, language, output picture)
    (os.path.join(HERE, "after_comted_to_cpp"), "CO.txt", "CO-MTED", "C++", "CO-MTED.png"),
    (os.path.join(HERE, "after_cwmted_to_cpp"), "CW.txt", "CW-MTED", "C++", "CW-MTED.png"),
    (JAVA, "CO.txt", "CO-MTED", "Java", "CO-MTED.png"),
    (JAVA, "CW.txt", "CW-MTED", "Java", "CW-MTED.png"),
]


def read_w1(path):
    """Return (tree numbers, distances) for the tv_0 vs tv_i lines, sorted by i."""
    points = []
    with open(path) as f:
        for line in f:
            if line.startswith("#") or not line.strip():
                continue
            _, tree2, value = line.rstrip("\n").split("\t")
            points.append((int(tree2[len("tv_"):-len(".jt")]), float(value)))
    points.sort()
    return [p[0] for p in points], [p[1] for p in points]


for folder, data, name, lang, picture in PLOTS:
    x, y = read_w1(os.path.join(folder, "w1", data))
    plt.figure(figsize=(18.4, 9.7))  # same size as W1-Test.png
    plt.plot(x, y)
    plt.xlabel("Tree")
    plt.ylabel(name + " Distance")
    plt.title("Testing %s (%s)" % (name, lang))
    plt.ylim(0, max(1.0, max(y) * 1.05))
    out = os.path.normpath(os.path.join(folder, picture))
    plt.savefig(out)
    plt.close()
    print("wrote %s  (%d trees, distance %.3f to %.3f)" % (out, len(x), min(y), max(y)))
