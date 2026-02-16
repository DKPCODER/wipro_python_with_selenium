import subprocess


# Goes to folder
#
# Shows files
#
# Reads CSV
#
# Captures CSV text
#
# Opens CSV in Excel
#
# Opens CSV in Notepad
path = r"C:\Users\deepa\OneDrive\Desktop\Python_Project\LabSession\Day3_feb07\data.csv"
folder = r"C:\Users\deepa\OneDrive\Desktop\Python_Project\LabSession\Day3_feb07"

print("=== Go To Folder And Show Files ===")
subprocess.run([
    "cmd", "/c",
    f"cd /d {folder} && dir"
])

print("\n=== Print CSV Content In CMD ===")
subprocess.run([
    "cmd", "/c",
    f"type {path}"
])

print("\n=== Capture CSV Content ===")
res = subprocess.run(
    ["cmd", "/c", f"type {path}"],
    capture_output=True,
    text=True
)
print(res.stdout)

print("=== Open CSV In Default App (Excel) ===")
subprocess.run([
    "cmd", "/c",
    f"start {path}"
])

print("=== Open CSV In Notepad ===")
subprocess.run([
    "notepad.exe",
    path
])

print("\n=== Done ===")




# Import subprocess module (used to run system / CMD commands from Python)
import subprocess


# subprocess.run() → Runs command and waits until it finishes
# subprocess.Popen() → Runs command in background (asynchronous)
# subprocess.PIPE → Used to capture output manually
# subprocess.CompletedProcess → Object returned by run() containing result
# subprocess.TimeoutExpired → Error when process takes too long
# subprocess.CalledProcessError → Error when command fails (if check=True used)


# ================================
# Command 1 → Show Files In Folder
# ================================

# shell=True → Runs command inside Windows CMD shell
# capture_output=True → Captures output instead of printing directly
# text=True → Converts output from bytes → string

result = subprocess.run(
    "dir",
    shell=True,
    capture_output=True,
    text=True
)

# Print command output
print("\n===== DIR COMMAND OUTPUT =====")
print(result.stdout)

# Print return code (0 = success)
print("Return Code:", result.returncode)


# ================================
# Command 2 → Show Network Details
# ================================

result = subprocess.run(
    "ipconfig",
    shell=True,
    capture_output=True,
    text=True
)

print("\n===== IPCONFIG OUTPUT =====")
print(result.stdout)


# ================================
# Command 3 → Show Python Version
# ================================

result = subprocess.run(
    "python --version",
    shell=True,
    capture_output=True,
    text=True
)

print("\n===== PYTHON VERSION =====")
print(result.stdout)


# ================================
# Command 4 → Example Error Handling
# ================================

# check=True → If command fails → raises error
try:
    subprocess.run(
        "wrongcommand",
        shell=True,
        check=True
    )
except subprocess.CalledProcessError:
    print("\nCommand Failed (Handled Error)")


# ================================
# Command 5 → Example Using List (Safer Method)
# ================================

# Recommended way → No shell=True → More secure
result = subprocess.run(
    ["cmd", "/c", "echo Safe Command Execution"],
    capture_output=True,
    text=True
)

print("\n===== SAFE COMMAND OUTPUT =====")
print(result.stdout)


print("\n===== PROGRAM FINISHED =====")
