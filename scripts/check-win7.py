"""Fails if a Windows build can't be loaded by Windows 7. Usage: check-win7.py <bin folder> <x64|x86>

It only checks the PE headers and static imports, it is not a replacement for testing on Windows 7.
"""
import glob
import os
import sys

import pefile

# Functions that don't exist in Windows 7: importing one of them stops the program from starting.
TOO_NEW = {
    "GetSystemTimePreciseAsFileTime", "CreateFile2", "CopyFile2", "SetThreadDescription", "GetThreadDescription",
    "GetDpiForWindow", "GetDpiForSystem", "GetDpiForMonitor", "SetProcessDpiAwareness", "SetProcessDpiAwarenessContext",
    "EnableNonClientDpiScaling", "WaitOnAddress", "WakeByAddressSingle", "WakeByAddressAll", "GetPointerType",
    "GetOverlappedResultEx", "GetCurrentPackageId", "PathCchCanonicalizeEx", "VirtualAlloc2", "MapViewOfFile3",
}
MACHINE = {"x64": 0x8664, "x86": 0x14C}

folder, arch = sys.argv[1], sys.argv[2]
files = glob.glob(os.path.join(folder, "*.exe")) + glob.glob(os.path.join(folder, "*.dll")) + glob.glob(os.path.join(folder, "*.ndll"))
if not any(f.endswith(".exe") for f in files):
    sys.exit("No .exe found in " + folder)

errors = []
for path in files:
    pe = pefile.PE(path)
    name = os.path.basename(path)
    version = (pe.OPTIONAL_HEADER.MajorSubsystemVersion, pe.OPTIONAL_HEADER.MinorSubsystemVersion)
    if pe.FILE_HEADER.Machine != MACHINE[arch]:
        errors.append(f"{name}: wrong architecture {hex(pe.FILE_HEADER.Machine)}, expected {arch}")
    if version > (6, 1):
        errors.append(f"{name}: requires Windows {version[0]}.{version[1]}")
    for library in getattr(pe, "DIRECTORY_ENTRY_IMPORT", []):
        for symbol in library.imports:
            if symbol.name and symbol.name.decode() in TOO_NEW:
                errors.append(f"{name}: imports {symbol.name.decode()} from {library.dll.decode()}")
    print(f"checked {name} (subsystem {version[0]}.{version[1]})")

for error in errors:
    print("::error::" + error)
sys.exit(1 if errors else 0)
