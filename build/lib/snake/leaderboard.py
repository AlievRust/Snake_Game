"""Leaderboard module for managing high scores."""

import json
import os
from typing import List, Dict


class Leaderboard:
    """Manages high scores with names and stores them to file."""

    def __init__(self, filename: str = "leaderboard.json"):
        """Initialize the leaderboard."""
        self.filename = filename
        self.scores: List[Dict[str, any]] = []
        self._load()

    def _load(self):
        """Load scores from file."""
        if os.path.exists(self.filename):
            try:
                with open(self.filename, 'r') as f:
                    self.scores = json.load(f)
            except (json.JSONDecodeError, IOError):
                self.scores = []
        else:
            self.scores = []

    def _save(self):
        """Save scores to file."""
        try:
            with open(self.filename, 'w') as f:
                json.dump(self.scores, f)
        except IOError:
            pass

    def add_score(self, name: str, score: int):
        """Add a new score and keep only top 10."""
        self.scores.append({"name": name, "score": score})
        # Sort by score descending
        self.scores.sort(key=lambda x: x["score"], reverse=True)
        # Keep only top 10
        self.scores = self.scores[:10]
        self._save()

    def get_top_scores(self) -> List[Dict[str, any]]:
        """Return the top scores."""
        return self.scores

    def is_high_score(self, score: int) -> bool:
        """Check if the score would make the leaderboard."""
        if len(self.scores) < 10:
            return True
        return score > self.scores[-1]["score"]