import itertools
import random
import unittest

from semicircle import maximum_balanced, worst_cut


def reference(n, sites):
    def imbalance(x):
        return abs(sum((0 < 2*((p-x) % n) < n) - (n < 2*((p-x) % n))
                       for p in sites))
    values = list(map(imbalance, range(n)))
    return max(values), values.index(max(values))


def all_subsets(pool):
    for k in range(len(pool)+1):
        yield from itertools.combinations(pool, k)


class TestSemicircle(unittest.TestCase):
    def test_all_pools(self):
        for n in range(2, 13, 2):
            opt = {}
            for pool in all_subsets(range(n)):
                imbalance = reference(n, pool)
                self.assertEqual(worst_cut(n, pool), imbalance)
                answer = maximum_balanced(n, pool)
                self.assertTrue(set(answer) <= set(pool))
                self.assertEqual(answer, tuple(sorted(set(answer))))
                self.assertLessEqual(reference(n, answer)[0], 1)
                if imbalance[0] <= 1:
                    opt[pool] = len(pool)
                else:
                    opt[pool] = max(opt[pool[:i] + pool[i+1:]] for i in range(len(pool)))
                self.assertEqual(len(answer), opt[pool], (n, pool, answer))

    def test_random(self):
        rng = random.Random(24017)
        for _ in range(180):
            n = rng.randrange(7, 18) * 2
            pool = rng.sample(range(n), rng.randrange(1,9))
            target = max(len(s) for s in all_subsets(pool) if reference(n,s)[0]<=1)
            answer = maximum_balanced(n, pool)
            self.assertEqual(len(answer), target)
            self.assertLessEqual(reference(n,answer)[0], 1)
            self.assertEqual(worst_cut(n,pool),reference(n,pool))

    def test_wrap(self):
        self.assertEqual(maximum_balanced(20, [0,9]), (0,9))
        self.assertEqual(maximum_balanced(20, [10,19]), (10,19))

    def test_multiplicity(self):
        self.assertEqual(maximum_balanced(10, iter([1,1,6,6,1])), (1,6))
        self.assertEqual(worst_cut(10, [1,1,6]), (0,0))

    def test_large_sparse(self):
        k = 10**80
        self.assertEqual(maximum_balanced(2*k,[0,k-1,k+1,k+4]), (0,k-1,k+1))
        self.assertEqual(worst_cut(2*k,[0,k-1]),(1,0))

    def test_bad_input(self):
        for fn in (maximum_balanced,worst_cut):
            for n,S in [(True,[]), (2.0,[]), (-2,[]),(3,[]),(0,[]),
                        (12,[1,12]),(8,[-2]),(8,[True]),(8,[2.0])]:
                with self.assertRaises(ValueError):
                    fn(n,S)


if __name__ == "__main__":
    unittest.main()
