import unittest
import json
import xml.etree.ElementTree as ET
from output_formats import emit_document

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
