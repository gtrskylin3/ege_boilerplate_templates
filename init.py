from pathlib import Path
for i in range(2, 16):
    with open(f"{Path(__file__).parent/str(i)}.py", 'w') as f:
        f.write("from utils import SolveHelper27\n\nFILENAME_A = ''\nFILENAME_B = ''\n\ndataA = [list(map(float, s.replace(',', '.').split())) for s in open(FILENAME_A + '.txt')]\ndataB = [list(map(float, s.replace(',', '.').split())) for s in open(FILENAME_B + '.txt')]")
        
    

