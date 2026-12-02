"""Qt-facing exercise, per-part quiz, persistence, and finite-example controller."""
from pathlib import Path
from PySide6.QtCore import QObject, Property, Signal, Slot
from topolab.core.example_validation import check_finite_topology_example
from topolab.core.complete_metric_spaces import available_complete_metric_proofs
from topolab.data.exercise_bank import get_exercises
from topolab.data.quiz_bank import get_quiz
from topolab.services.draft_store import DraftStore


class ExerciseController(QObject):
    exercisesChanged = Signal()
    currentChanged = Signal()
    feedbackChanged = Signal()
    progressChanged = Signal()

    def __init__(self, progress_file=None):
        super().__init__()
        self._all = get_exercises()
        self._exercises = get_exercises()
        self._sheet = "ALL"
        self._current_id = self._exercises[0]["id"]
        self._part = 0
        self._feedback = ""
        path = progress_file or Path.home() / ".topolab" / "progress.json"
        self._store = DraftStore(path)

    @Property("QVariantList", notify=exercisesChanged)
    def exercises(self):
        return self._exercises

    @Property("QVariantList", constant=True)
    def completeMetricLessons(self):
        """General theorem lessons for the Complete Spaces exercise sheet."""
        definitions = [
            {
                "identifier": "definition-metric-convergence",
                "source": "Core definition · Metric convergence",
                "title": "Convergence in a metric space",
                "statement": "A sequence (xₙ) converges to x∈X if for every ε>0 there exists N such that n≥N implies d(xₙ,x)<ε.",
                "assumptions": ["(X,d) is a metric space.", "x belongs to X."],
                "strategy": "Every sufficiently late term must lie in every ball around the proposed limit.",
                "steps": ["Choose an arbitrary ε>0.", "Find an index N after which all terms lie in B(x,ε).", "This is exactly the metric definition of xₙ→x."],
                "conclusion": "The sequence eventually remains inside every open ball centred at its limit.",
            },
            {
                "identifier": "definition-cauchy-sequence",
                "source": "Core definition · Cauchy sequence",
                "title": "Cauchy sequence",
                "statement": "A sequence (xₙ) in X is Cauchy if for every ε>0 there exists N such that m,n≥N implies d(xₙ,xₘ)<ε.",
                "assumptions": ["(X,d) is a metric space."],
                "strategy": "Late terms must become arbitrarily close to one another, without first specifying a limit.",
                "steps": ["Choose an arbitrary ε>0.", "Find one threshold N that works for every pair of indices m,n≥N.", "Require the distance between those two terms to be smaller than ε."],
                "conclusion": "Cauchyness is an internal condition on the sequence; it does not by itself assert that a limit exists in X.",
            },
            {
                "identifier": "definition-complete-metric-space",
                "source": "Core definition · Completeness",
                "title": "Complete metric space",
                "statement": "A metric space (X,d) is complete if every Cauchy sequence in X converges to a point that belongs to X.",
                "assumptions": ["(X,d) is a metric space."],
                "strategy": "Check both parts: every Cauchy sequence has a limit, and that limit lies in the same space.",
                "steps": ["Start with an arbitrary Cauchy sequence in X.", "Show that it converges.", "Verify that its limit is an element of X."],
                "conclusion": "Completeness rules out Cauchy sequences whose only possible limits lie outside the space.",
            },
            {
                "identifier": "definition-induced-metric",
                "source": "Core definition · Subspaces",
                "title": "Induced metric on a subset",
                "statement": "For A⊆X, the induced metric is d_A(a,b)=d(a,b) for all a,b∈A.",
                "assumptions": ["(X,d) is a metric space.", "A is a subset of X."],
                "strategy": "Restrict the original distance function to pairs of points that belong to A.",
                "steps": ["Keep the same distance values as in X.", "Restrict the domain of the metric to A×A.", "Convergence and Cauchyness in A use these unchanged distances, but a limit in A must belong to A."],
                "conclusion": "The subset inherits its distances from X; completeness depends on whether Cauchy limits remain inside A.",
            },
        ]
        return definitions + [
            {
                "identifier": proof.identifier,
                "source": proof.source,
                "title": proof.title,
                "statement": proof.statement,
                "assumptions": list(proof.assumptions),
                "strategy": proof.strategy,
                "steps": list(proof.steps),
                "conclusion": proof.conclusion,
            }
            for proof in available_complete_metric_proofs()
        ]

    @Property("QVariantMap", notify=currentChanged)
    def currentExercise(self):
        return next((item for item in self._exercises
                     if item["id"] == self._current_id), {})

    @Property(int, notify=currentChanged)
    def currentPartIndex(self):
        return self._part

    @Property("QVariantMap", notify=currentChanged)
    def currentQuiz(self):
        try:
            return get_quiz(self._current_id, self._part)
        except ValueError:
            return {}

    @Property(str, notify=feedbackChanged)
    def feedback(self):
        return self._feedback

    @Property("QVariantMap", notify=progressChanged)
    def progress(self):
        return self._store.get_stats(self._current_id, self._part)

    @Slot(str)
    def setSheet(self, sheet):
        if sheet not in {"ALL", "N1", "N2", "N3", "CH2", "CH3"}:
            return
        self._sheet = sheet
        self._exercises = get_exercises(sheet)
        self._current_id = self._exercises[0]["id"]
        self._part = 0
        self._feedback = ""
        self.exercisesChanged.emit()
        self.currentChanged.emit()
        self.feedbackChanged.emit()
        self.progressChanged.emit()

    @Slot(str)
    def selectExercise(self, exercise_id):
        if any(item["id"] == exercise_id for item in self._exercises):
            self._current_id, self._part, self._feedback = exercise_id, 0, ""
            self.currentChanged.emit()
            self.feedbackChanged.emit()
            self.progressChanged.emit()

    @Slot(int)
    def setCurrentPart(self, part_index):
        if 0 <= part_index < len(self.currentExercise.get("parts", [])):
            self._part, self._feedback = part_index, ""
            self.currentChanged.emit()
            self.feedbackChanged.emit()
            self.progressChanged.emit()

    @Slot(str, int, result=str)
    def draftFor(self, exercise_id, part_index):
        if not any(item["id"] == exercise_id for item in self._all):
            return ""
        try:
            return self._store.get_draft(exercise_id, part_index)
        except ValueError:
            return ""

    @Slot(str, int, str, result=bool)
    def saveDraft(self, exercise_id, part_index, draft):
        exercise = next((item for item in self._all
                         if item["id"] == exercise_id), None)
        if exercise is None or not 0 <= part_index < len(exercise["parts"]):
            return False
        self._store.save_draft(exercise_id, part_index, draft)
        return True

    @Slot(int, result="QVariantMap")
    def checkAnswer(self, selected_index):
        quiz = self.currentQuiz
        if not quiz:
            return {"valid": False, "correct": False,
                    "message": "No quiz question is available."}
        correct = selected_index == quiz["answer"]
        stats = self._store.record_attempt(self._current_id, self._part, correct)
        prefix = "Correct. " if correct else (
            "Not quite. The correct answer is: " + quiz["options"][quiz["answer"]] + ". "
        )
        self._feedback = prefix + quiz["explanation"]
        self.feedbackChanged.emit()
        self.progressChanged.emit()
        return {"valid": True, "correct": correct, "message": self._feedback,
                "correctIndex": quiz["answer"], "attempts": stats["attempts"],
                "correctAttempts": stats["correct"]}

    @Slot()
    def clearFeedback(self):
        self._feedback = ""
        self.feedbackChanged.emit()

    @Slot(str, str, str, result="QVariantMap")
    def checkFiniteExample(self, universe, topology, subset):
        return check_finite_topology_example(universe, topology, subset)
