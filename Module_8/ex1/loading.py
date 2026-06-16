import sys


def load_programs() -> bool:
    print("LOADING STATUS: Loading programs...")
    print("Checking dependencies:")

    all_good = True

    try:
        import pandas
        print(f"[OK] pandas ({pandas.__version__}) - Data manipulation ready")
    except ImportError:
        print("[ERROR] pandas is missing. Please install it.")
        all_good = False

    try:
        import numpy
        print(f"[OK] numpy ({numpy.__version__})"
               "- Numerical computation ready")
    except ImportError:
        print("[ERROR] numpy is missing. Please install it.")
        all_good = False

    try:
        import requests
        print(f"[OK] requests ({requests.__version__}) - Network access ready")
    except ImportError:
        print("[ERROR] requests is missing. Please install it.")
        all_good = False

    try:
        import matplotlib
        print(f"[OK] matplotlib ({matplotlib.__version__})"
               "- Visualization ready")
    except ImportError:
        print("[ERROR] matplotlib is missing. Please install it.")
        all_good = False

    return all_good


def analyze_matrix() -> None:
    import pandas
    import matplotlib.pyplot as plt
    import requests

    print("\nAnalyzing Matrix data...")
    print("Fetching top AI models from Hugging Face...")
    url = "https://huggingface.co/api/models?pipeline_tag=text-generation&sort=downloads&direction=-1&limit=10"

    response = requests.get(url)
    data = response.json()
    print(f"Processing {len(data)} AI models...")
    data_frame = pandas.DataFrame(data)

    print("Generating visualization...")

    plt.figure(figsize=(12, 6))

    data_frame = data_frame.sort_values(by='downloads', ascending=True)

    plt.barh(data_frame['modelId'], data_frame['downloads'], color='teal')

    plt.title("The Matrix: Top 10 Most Downloaded Text-Generation AIs")
    plt.xlabel("Number of Downloads")
    plt.ylabel("AI Model Name")
    plt.tight_layout()
    plt.savefig("matrix_analysis.png")

    print("Analysis complete!")
    print("Results saved to: matrix_analysis.png")


def main() -> None:
    if load_programs():
        analyze_matrix()
    else:
        sys.exit(1)


if __name__ == "__main__":
    main()
