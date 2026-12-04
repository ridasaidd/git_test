import unittest
from fixture_dep import fixture_value
class DependencyAcceptance(unittest.TestCase):
 def test_locked_dependency(self): self.assertEqual(fixture_value(), 73)
