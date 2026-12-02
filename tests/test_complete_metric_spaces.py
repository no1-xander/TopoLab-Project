import pytest

from topolab.core.complete_metric_spaces import (
    available_complete_metric_proofs,
    check_finite_metric_space_complete,
    check_metric_sequence_bounded,
    check_metric_sequence_cauchy,
    check_metric_sequence_convergence,
    get_complete_metric_proof,
)
from topolab.core.metrics import FiniteMetricSpace
from topolab.core.sequences import EventuallyPeriodicSequence


def line_metric(points):
    return FiniteMetricSpace(
        points,
        {(x, y): abs(x - y) for x in points for y in points},
    )


class CompleteMetricProofLibraryTests:
    def test_all_sheet_theorems_have_complete_walkthroughs(self):
        proofs = available_complete_metric_proofs()
        assert len(proofs) == 8
        assert len({proof.identifier for proof in proofs}) == 8
        for proof in proofs:
            assert proof.source
            assert proof.statement
            assert proof.assumptions
            assert proof.strategy
            assert len(proof.steps) >= 3
            assert proof.conclusion

    def test_each_exercise_theorem_is_retrievable(self):
        for proof in available_complete_metric_proofs():
            assert get_complete_metric_proof(proof.identifier) == proof

    def test_unknown_proof_is_rejected(self):
        with pytest.raises(KeyError):
            get_complete_metric_proof("not-a-theorem")


class FiniteMetricSequenceEngineTests:
    def test_constant_repeating_tail_is_cauchy(self):
        result = check_metric_sequence_cauchy(
            line_metric({0, 1, 2}),
            EventuallyPeriodicSequence((2, 1), (0,)),
        )
        assert result.is_cauchy
        assert result.eventual_threshold == 2
        assert result.witness_pair is None

    def test_nonconstant_cycle_is_not_cauchy(self):
        result = check_metric_sequence_cauchy(
            line_metric({0, 1}),
            EventuallyPeriodicSequence((), (0, 1)),
        )
        assert not result.is_cauchy
        assert result.witness_pair is not None
        assert result.witness_distance == 1
        assert result.witness_epsilon == 0.5

    def test_convergence_ignores_finite_prefix(self):
        result = check_metric_sequence_convergence(
            line_metric({0, 1, 2}),
            EventuallyPeriodicSequence((2, 1), (0,)),
            0,
        )
        assert result.converges
        assert result.eventual_threshold == 2

    def test_wrong_limit_is_rejected_by_recurring_witness(self):
        result = check_metric_sequence_convergence(
            line_metric({0, 1}),
            EventuallyPeriodicSequence((0,), (1,)),
            0,
        )
        assert not result.converges
        assert result.witness_value == 1
        assert result.witness_distance == 1

    def test_every_eventually_periodic_finite_space_sequence_is_bounded(self):
        result = check_metric_sequence_bounded(
            line_metric({0, 1, 2}),
            EventuallyPeriodicSequence((0, 2), (1,)),
        )
        assert result.is_bounded
        assert result.radius == 1

    def test_finite_metric_space_is_complete(self):
        result = check_finite_metric_space_complete(line_metric({0, 1, 2}))
        assert result.is_complete
        assert result.number_of_points == 3

    def test_invalid_metric_is_rejected(self):
        invalid = FiniteMetricSpace(
            {0, 1},
            {(0, 0): 0, (0, 1): 2, (1, 0): 1, (1, 1): 0},
        )
        with pytest.raises(ValueError, match="valid finite metric space"):
            check_metric_sequence_cauchy(invalid, EventuallyPeriodicSequence((), (0,)))


def test_sequence_terms_outside_metric_space_are_rejected():
    with pytest.raises(ValueError, match="Every term"):
        check_metric_sequence_cauchy(
            line_metric({0, 1}),
            EventuallyPeriodicSequence((), (0, 2)),
        )


def test_convergence_limit_outside_metric_space_is_rejected():
    with pytest.raises(ValueError, match="proposed limit"):
        check_metric_sequence_convergence(
            line_metric({0, 1}),
            EventuallyPeriodicSequence((), (0,)),
            2,
        )
