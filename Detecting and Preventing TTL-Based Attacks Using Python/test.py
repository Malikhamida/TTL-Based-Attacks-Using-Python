import pydivert

try:
    with pydivert.WinDivert("true") as w:
        print("WinDivert is accessible.")
except Exception as e:
    print("WinDivert is not accessible:", e)
