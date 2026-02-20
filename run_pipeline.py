import os

def run_pipeline():
    print("\n🚀 Running AI Mars Colony Resource Management Pipeline...\n")

    print("STEP 1: Generating Dataset...")
    os.system("python generate_dataset.py")

    print("\nSTEP 2: Training Models...")
    os.system("python train_model.py")

    print("\nSTEP 3: Predicting Risks + AI Actions...")
    os.system("python predict_resources.py")

    print("\nSTEP 4: Plotting Graphs...")
    os.system("python plot_graphs.py")

    print("\nSTEP 5: Generating Mission Report...")
    os.system("python generate_report.py")

    print("\n✅ PIPELINE COMPLETED SUCCESSFULLY!")
    print("📌 Check outputs/ folder for predictions, graphs, and report.\n")

if __name__ == "__main__":
    run_pipeline()
