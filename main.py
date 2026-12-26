import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt","w") as f:
    f.write("My umbrella did not break — it saw the rain, filed for early retirement, and left me as its emergency contact.")
