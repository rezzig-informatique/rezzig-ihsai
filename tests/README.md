Tests (run on Linux with Google Chrome headless, not part of the exe build):

    pip install pyreadstat pandas numpy scipy openpyxl
    cd tests
    python3 make_test_files.py
    python3 run_harness.py t_plain.sav t_comp.sav t_z.zsav t.xlsx   # reads files with the app code and re-saves .sav
    python3 compare_with_original.py                               # compares with the original data and reads the re-saved file with ReadStat

`run_harness.py` expects the app at `../src/index.html` (edit the path if needed).
