from functions.write_file import write_file
import unittest

class TestFileInfo(unittest.TestCase):
    def test_text_write1(self):
        print(f"\n\nResult for successful write of text")
        res = write_file("calculator","lorem2.txt","wait, this isn't lorem ipsum")
        print(res) 
    def test_text_write2(self):
        print(f"\n\nResult for successful write of text")
        res = write_file("calculator","pkg/morelorem.txt","lorem ipsum dolor sit amet")
        print(res)
    def test_text_write3(self):
        print(f"\n\nResult for successful write of text, with subdirectory creation")
        res = write_file("calculator","pkg/subfolder/morelorem.txt","lorem ipsum dolor sit amet")
        print(res)
    def test_text_write_invalid(self):
        print(f"\n\nResult for unsuccessful write of text")
        res = write_file("calculator","/tmp/temp.txt","this should not be allowed")
        print(res)

if __name__ == "__main__":
    unittest.main()