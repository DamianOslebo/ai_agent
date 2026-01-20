from functions.run_python_file import run_python_file
import unittest

class TestFileInfo(unittest.TestCase):
    def test_run_script1(self):
        print(f"\n\nRunning calculator script without arguments")
        res = run_python_file("calculator","main.py")
        print(res)

    def test_run_script2(self):
        print(f"\n\nRunning calculator script with arguments")
        res = run_python_file("calculator","main.py","3 + 5")
        print(res)

    def test_run_script3(self):
        print(f"\n\nResult for running the calculator tests")
        res = run_python_file("calculator","tests.py")
        print(res)
    
    def test_run_script4(self):
        print(f"\n\nResult for trying to run file outside path")
        res = run_python_file("calculator","../main.py")
        print(res)
    
    def test_run_script5(self):
        print(f"\n\nResult for not a file found")
        res = run_python_file("calculator","nonexistent.py")
        print(res)

    def test_run_script6(self):
        print(f"\n\nResult for trying to run a non-python script")
        res = run_python_file("calculator","lorem.txt")
        print(res)

if __name__ == "__main__":
    unittest.main()