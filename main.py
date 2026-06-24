import os

print("Running ETL Pipeline...\n")

os.system("py src/ingestion.py")
os.system("py src/preprocessing.py")
os.system("py src/validate.py")
os.system("py src/load.py")
os.system("py src/train.py")

print("\nPipeline Completed Successfully!")