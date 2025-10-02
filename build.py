import PyInstaller.__main__
import shutil
import os

APP_NAME = "SyncDocProp"
SCRIPT = "SyncDocProp.py"
DIST_DIR = "dist"

# # Clean old builds
# for folder in ["build", "dist", f"{APP_NAME}.spec"]:
#     if os.path.exists(folder):
#         if os.path.isdir(folder):
#             shutil.rmtree(folder)
#         else:
#             os.remove(folder)

# Run PyInstaller
PyInstaller.__main__.run([
    "--onefile",              # single executable
    "--noconsole",            # remove console window (optional)
    "--name", APP_NAME,       # executable name
    SCRIPT
])

# Move exe into output/
if not os.path.exists(DIST_DIR):
    os.makedirs(DIST_DIR)

# shutil.move(os.path.join("dist", APP_NAME + ".exe"),
#             os.path.join(DIST_DIR, APP_NAME + ".exe"))

print(f"✅ Build complete! EXE is in {DIST_DIR}/")