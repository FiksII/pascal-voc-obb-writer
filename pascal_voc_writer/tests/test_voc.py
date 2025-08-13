from unittest import TestCase
from pascal_voc_writer import Writer
import os

class TestVOCWriter(TestCase):
    def test_voc_writer(self):
        writer = Writer('test_image.jpg', 640, 480)
        writer.addObject('cat', 50, 50, 200, 200)
        writer.addObject('dog', 100, 100, 300, 300, rotation=5)

        # Save the annotation to a file
        writer.save('test_annotation.xml')

        # Check if the file was created
        self.assertTrue(os.path.exists('test_annotation.xml'))

        # Clean up the created files
        os.remove('test_annotation.xml')
