import unittest

from solutions import google as g


class Google(unittest.TestCase):
    def test_longest_consecutive(self):
        self.assertEqual(g.longest_consecutive([100, 4, 200, 1, 3, 2]), 4)
        self.assertEqual(g.longest_consecutive([]), 0)

    def test_decode(self):
        self.assertEqual(g.decode_string("3[a2[c]]"), "accaccacc")
        self.assertEqual(g.decode_string("2[abc]3[cd]ef"), "abcabccdcdcdef")
        self.assertEqual(g.decode_string("10[a]"), "a" * 10)

    def test_koko(self):
        self.assertEqual(g.min_eating_speed([3, 6, 7, 11], 8), 4)
        self.assertEqual(g.min_eating_speed([30, 11, 23, 4, 20], 5), 30)

    def test_open_lock(self):
        self.assertEqual(g.open_lock(["0201", "0101", "0102", "1212", "2002"], "0202"), 6)
        self.assertEqual(g.open_lock(["0000"], "8888"), -1)

    def test_division(self):
        res = g.calc_equation([["a", "b"], ["b", "c"]], [2.0, 3.0], [["a", "c"], ["b", "a"], ["a", "e"], ["a", "a"], ["x", "x"]])
        self.assertAlmostEqual(res[0], 6.0)
        self.assertAlmostEqual(res[1], 0.5)
        self.assertEqual(res[2:], [-1.0, 1.0, -1.0])

    def test_accounts(self):
        accounts = [["John", "a@m.com", "b@m.com"], ["John", "c@m.com", "a@m.com"], ["Mary", "m@m.com"], ["John", "z@m.com"]]
        out = sorted(g.accounts_merge(accounts))
        self.assertEqual(out, [["John", "a@m.com", "b@m.com", "c@m.com"], ["John", "z@m.com"], ["Mary", "m@m.com"]])

    def test_trie(self):
        t = g.Trie()
        t.insert("apple")
        self.assertTrue(t.search("apple"))
        self.assertFalse(t.search("app"))
        self.assertTrue(t.startsWith("app"))
        t.insert("app")
        self.assertTrue(t.search("app"))

    def test_calendar(self):
        c = g.MyCalendar()
        self.assertTrue(c.book(10, 20))
        self.assertFalse(c.book(15, 25))
        self.assertTrue(c.book(20, 30))
        self.assertFalse(c.book(5, 11))

    def test_edit_distance(self):
        self.assertEqual(g.min_distance("horse", "ros"), 3)
        self.assertEqual(g.min_distance("", "abc"), 3)

    def test_chain(self):
        self.assertEqual(g.longest_str_chain(["a", "b", "ba", "bca", "bda", "bdca"]), 4)
        self.assertEqual(g.longest_str_chain(["abcd", "dbqca"]), 1)


if __name__ == "__main__":
    unittest.main()
