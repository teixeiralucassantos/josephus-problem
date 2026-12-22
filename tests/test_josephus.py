import random

import pytest

from josephus_problem import elimination_order, survivor_position_iterative, survivor_position_recursive


class TestValidation:
    @pytest.mark.parametrize("func", [survivor_position_recursive, survivor_position_iterative, elimination_order])
    def test_n_less_than_one_raises(self, func):
        with pytest.raises(ValueError):
            func(0, 3)

    @pytest.mark.parametrize("func", [survivor_position_recursive, survivor_position_iterative, elimination_order])
    def test_k_less_than_one_raises(self, func):
        with pytest.raises(ValueError):
            func(5, 0)


class TestKnownExamples:
    def test_a_single_person_always_survives(self):
        assert survivor_position_recursive(1, 5) == 1
        assert survivor_position_iterative(1, 5) == 1

    def test_the_classic_forty_one_people_every_third_example(self):
        """A widely cited historical instance of this problem: with
        41 people and every 3rd person eliminated, position 31 is
        the well-known correct survivor."""
        assert survivor_position_recursive(41, 3) == 31
        assert survivor_position_iterative(41, 3) == 31

    def test_k_equal_to_one_eliminates_in_original_order_leaving_the_last_person(self):
        assert survivor_position_recursive(5, 1) == 5
        assert elimination_order(5, 1) == [1, 2, 3, 4, 5]


class TestEliminationOrder:
    def test_returns_every_position_exactly_once(self):
        order = elimination_order(7, 3)
        assert sorted(order) == list(range(1, 8))

    def test_a_known_small_example(self):
        assert elimination_order(5, 2) == [2, 4, 1, 5, 3]

    def test_the_last_eliminated_position_is_the_survivor(self):
        order = elimination_order(10, 4)
        assert order[-1] == survivor_position_recursive(10, 4)


class TestRecursiveAndIterativeAgree:
    def test_both_implementations_agree_across_many_cases(self):
        """The two O(n) implementations of the same recurrence must
        always produce identical results - any divergence would
        mean at least one of them has a bug in translating the
        recursive relation into the respective recursive or
        iterative form."""
        rng = random.Random(1)
        for _ in range(100):
            n = rng.randint(1, 50)
            k = rng.randint(1, 15)
            assert survivor_position_recursive(n, k) == survivor_position_iterative(n, k)


class TestAllThreeMethodsAgreeWithSimulation:
    def test_the_recurrence_based_survivor_matches_direct_simulation(self):
        """The strongest available correctness check: both O(n)
        recurrence-based implementations must agree with the
        ground-truth answer obtained by actually simulating the
        full elimination process - confirming the recurrence itself
        (not just internal consistency between its two
        implementations) is correctly modeling the real problem."""
        rng = random.Random(2)
        for _ in range(100):
            n = rng.randint(1, 30)
            k = rng.randint(1, 10)
            simulated_survivor = elimination_order(n, k)[-1]
            assert survivor_position_recursive(n, k) == simulated_survivor
            assert survivor_position_iterative(n, k) == simulated_survivor
