import ctypes, os, sys
KICAD_BIN = r"C:\Program Files\KiCad\10.0\bin"
os.add_dll_directory(KICAD_BIN)
os.environ.setdefault("SPICE_LIB_DIR", os.path.join(KICAD_BIN, "..", "share", "ngspice"))
dll = ctypes.CDLL(os.path.join(KICAD_BIN, "ngspice.dll"))
PRINT = ctypes.CFUNCTYPE(ctypes.c_int, ctypes.c_char_p, ctypes.c_int, ctypes.c_void_p)
STAT  = ctypes.CFUNCTYPE(ctypes.c_int, ctypes.c_char_p, ctypes.c_int, ctypes.c_void_p)
EXIT  = ctypes.CFUNCTYPE(ctypes.c_int, ctypes.c_int, ctypes.c_bool, ctypes.c_bool, ctypes.c_int, ctypes.c_void_p)
LOG=[]
@PRINT
def _p(s, i, u):
    LOG.append(s.decode(errors="replace")); return 0
@STAT
def _s(s, i, u): return 0
@EXIT
def _e(st, unl, quit, i, u): return 0
dll.ngSpice_Init(_p, _s, _e, None, None, None, None)
def cmd(c): return dll.ngSpice_Command(c.encode())
def circ(text):
    lines=[l for l in text.strip().splitlines()]+[".end"]
    arr=(ctypes.c_char_p*(len(lines)+1))(*[l.encode() for l in lines], None)
    return dll.ngSpice_Circ(arr)
