"""
Public architectural contracts for SAPIA Assist (Offline Knowledge Retrieval Engine).
Production implementation is maintained in a private repository.
"""

from dataclasses import dataclass
from typing import Protocol, Sequence


@dataclass(frozen=True)
class KnowledgeChunkSpec:
    chunk_id: str
    source_document: str
    title: str
    content: str
    is_protected_seed: bool = False


@dataclass(frozen=True)
class RetrievalHitSpec:
    chunk: KnowledgeChunkSpec
    relevance_score: float


class LocalKnowledgeRetrieverPort(Protocol):
    """Contract for offline TF-IDF document indexing and query ranking."""

    def warmup_user_index(self, user_id: str) -> None:
        ...

    def reindex_knowledge_base(self) -> int:
        ...

    def query_rules(
        self,
        question: str,
        top_k: int = 5,
    ) -> Sequence[RetrievalHitSpec]:
        ...
