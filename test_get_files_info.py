from functions.get_files_info import get_files_info
import unittest

class TestFileInfo(unittest.TestCase):
    def test_invalid_dir(self):
        print(f"\n\nResult for '/bin' directory")
        res = get_files_info("calculator","/bin")
        print(res)
    def test_prevent_escape(self):
        print(f"\n\nResult for '../' directory")
        res = get_files_info("calculator","../")
        print(res)
    def test_filepath1(self):
        print(f"\n\nResult for 'pkg' directory")
        res = get_files_info("calculator","pkg")
        print(res)
    def test_filepath2(self):
        print(f"\n\nResult for current directory")
        res = get_files_info("calculator",".")
        print(res)

if __name__ == "__main__":
    unittest.main()