import ctypes
import os
import sys
from python_gui.main_gui import start_gui

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LIB_ADI = 'calculator.dll'
LIB_PATH = os.path.join(BASE_DIR, LIB_ADI)

DOUBLE = ctypes.c_double
INT = ctypes.c_int
VOID = None

def run_app():
    try:
        c_lib = ctypes.CDLL(LIB_PATH)
        print(f"Successfully loaded DLL ({LIB_ADI}).")

        func_specs = {
            'add': ([DOUBLE, DOUBLE], VOID),
            'subtract': ([DOUBLE, DOUBLE], VOID),
            'multiply': ([DOUBLE, DOUBLE], VOID),
            'divide': ([DOUBLE, DOUBLE], VOID),
        }

        for func_name, (args, ret) in func_specs.items():
            func = getattr(c_lib, func_name)
            func.argtypes = args
            func.restype = ret
        print("Successfully defined C function signatures.")

        c_result_ptr = DOUBLE.in_dll(c_lib, 'result')
        print("Successfully linked global result variable (result).")

        print("Starting GUI...")
        start_gui(c_lib, c_result_ptr)

    except FileNotFoundError:
        print(f"ERROR: Could not find {LIB_ADI}. Make sure you are on the root directory.")
        sys.exit(1)

    except AttributeError as e:
        print(f"ERROR: Could not find a function or 'result' variable inside the DLL. ({e})")
        print("Make sure you recompile the DLL with DLL_EXPORT macros.")
        sys.exit(1)

    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        sys.exit(1)

if __name__ == "__main__":
    run_app()
