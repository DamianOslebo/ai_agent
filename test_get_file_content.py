from functions.get_file_content import get_file_content
import unittest

class TestFileInfo(unittest.TestCase):
    def test_text_read1(self):
        print(f"\n\nResult for successful read of text, with truncation")
        res = get_file_content("calculator","lorem.txt")
        print(res)
    def test_text_read2(self):
        print(f"\n\nResult for successful read of text")
        res = get_file_content("calculator","main.py")
        print(res)
    def test_text_read3(self):
        print(f"\n\nResult for successful read of text")
        res = get_file_content("calculator","pkg/calculator.py")
        print(res)
    def test_prevent_escape(self):
        print(f"\n\nResult for invalid path")
        res = get_file_content("calculator","/bin/cat")
        print(res)
    def test_not_a_file(self):
        print(f"\n\nResult for not a file found")
        res = get_file_content("calculator","pkg/does_not_exist.py")
        print(res)

if __name__ == "__main__":
    unittest.main()