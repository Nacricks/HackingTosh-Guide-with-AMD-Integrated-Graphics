"""After an OC (Clean) Snapshot, restore everything to match the reference config
(order, disabled entries, drivers, ACPI) and keep only the new kext entries, untouched.
Usage: python repair_snapshot.py <snapshot config> <reference config>"""
import os, plistlib, shutil, sys
p, ref = sys.argv[1:3]
snap = plistlib.load(open(p, "rb"))
base = plistlib.load(open(ref, "rb"))
before = {k["BundlePath"] for k in base["Kernel"]["Add"]}
new = [k for k in snap["Kernel"]["Add"] if k["BundlePath"] not in before]
if not new:
    sys.exit("The snapshot added no new entries: nothing was changed.")
base["Kernel"]["Add"] += new  # at the end: after Lilu
shutil.copy2(p, p[:-6] + ".SNAPSHOT.plist")
with open(p, "wb") as f:
    plistlib.dump(base, f, sort_keys=False); f.flush(); os.fsync(f.fileno())
c = plistlib.load(open(p, "rb"))
print("new:", [(k["BundlePath"], k["Enabled"]) for k in new])
print("disabled:", [k["BundlePath"] for k in c["Kernel"]["Add"] if not k["Enabled"]])
