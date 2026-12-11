import unittest
import json
import xml.etree.ElementTree as ET
from output_formats import emit_document, decode_source, FORMATS

class Formats(unittest.TestCase):
    def test_formats(self):
        paths = ["src/a.py", "src/b&.txt"]
        data = ["print('<&>')\n", "```\nUnicode: café 雪\n"]
        for fmt in ("md","txt","xml","json"):
            out = []
            emit_document(fmt,"Example & project",paths,data.__getitem__,out.append)
            result = "".join(out)
            if fmt == "json":
                self.assertEqual([f["content"] for f in json.loads(result)["files"]],data)
            elif fmt == "xml":
                self.assertEqual([f.text for f in ET.fromstring(result).findall("files/file")],data)
            else:
                for content in data:
                    self.assertIn(content,result)
            if fmt == "md":
                self.assertIn("````text",result)

    def test_preserve_whitespace(self):
        content = "def f():\r\n\t# café 雪 <&>\r\n\treturn 'x'  \n\n"
        for fmt in FORMATS:
            out = []
            emit_document(fmt, "Project", ["src/a.py"], lambda i: content, out.append)
            result = "".join(out)
            if fmt == "xml":
                self.assertEqual(ET.fromstring(result).find("files/file").text, content)
            elif fmt == "json":
                self.assertEqual(json.loads(result)["files"][0]["content"], content)
            else:
                self.assertIn(content, result)
            if fmt == "txt":
                self.assertIn("=" * 80 + "\nDIRECTORY: src\nFILE:      src/a.py\n" + "=" * 80, result)

    def test_encoding(self):
        content = "雪\r\n\t  x"
        for encoding in ("utf-8", "utf-8-sig", "utf-16", "utf-32"):
            self.assertEqual(decode_source(content.encode(encoding)), content)
        with self.assertRaises(UnicodeDecodeError):
            decode_source(b"\xff")
    
    def test_xml_rejects_illegal_control(self):
        with self.assertRaises(ValueError):
            emit_document("xml", "P", ["a.txt"], lambda i: "a\x01b", lambda s: None)
