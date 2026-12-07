"""Episodic-to-semantic long-term memory consolidator for AI agents."""

from __future__ import annotations

from typing import Dict, List


class MemoryConsolidator:
    @staticmethod
    def consolidate(episodes: List[Dict[str, str]]) -> Dict[str, List[str]]:
        facts: Dict[str, List[str]] = {}
        for ep in episodes:
            topic = ep.get("topic", "general")
            fact = ep.get("fact", "").strip()
            if fact and fact not in facts.setdefault(topic, []):
                facts[topic].append(fact)
        return facts
