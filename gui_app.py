"""Desktop GUI launcher for Sanctions List Matcher."""

from finforensic_core.gui import launch
from finforensic_sanctions_matcher.sanctions import analyze

if __name__ == "__main__":
    launch("Sanctions List Matcher", analyze, db_path="finforensic-sanctions-matcher-cases.db")
