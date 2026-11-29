"""Append-only, hash-chained storage for JORKM entries. Each stored record contains a copy of the original entry, the previous record's digest, and its own SHA-256 digest. The store keeps an independent head digest and record count so ordinary deletion of the tail is detectable. """

from __future__ import annotations

import copy
import hashlib
import json
from typing import Any, Dict, Iterable, List, Optional


class TamperDetected(Exception):
    """Raised when a stored entry or the hash-chain structure is altered."""


class HashChainedStore:
    """A small in-memory append-only store for JSON-compatible entries."""

    GENESIS_HASH = "0" * 64

    def __init__(self, entries: Optional[Iterable[Dict[str, Any]]] = None) -> None:
        self._records: List[Dict[str, Any]] = []
        self._head_hash = self.GENESIS_HASH
        self._entry_count = 0
        if entries is not None:
            for entry in entries:
                self.append(entry)

@staticmethod
    def _canonical_json(value: Any) -> str:
        try:
            return json.dumps(
                value, sort_keys=True, separators=(",", ":"), ensure_ascii=False
            )
        except (TypeError, ValueError) as exc:
            raise ValueError("Entry must contain only JSON-serializable values") from exc

@classmethod
    def _digest(cls, index: int, entry: Dict[str, Any], previous_hash: str) -> str:
        payload = {
            "index": index,
            "entry": entry,
            "previous_hash": previous_hash,
        }
        encoded = cls._canonical_json(payload).encode("utf-8")
        return hashlib.sha256(encoded).hexdigest()

    def append(self, entry: Dict[str, Any]) -> str:
        """Append an entry and return its SHA-256 digest."""
        if not isinstance(entry, dict):
            raise TypeError("Entry must be a dictionary")

        stored_entry = copy.deepcopy(entry)
        # Validate serializability before changing the store.
        self._canonical_json(stored_entry)
        index = self._entry_count
        previous_hash = self._head_hash
        digest = self._digest(index, stored_entry, previous_hash)
        self._records.append(
            {
                "index": index,
                "entry": stored_entry,
                "previous_hash": previous_hash,
                "hash": digest,
            }
        )
        self._entry_count += 1
        self._head_hash = digest
        return digest

    def verify(self) -> bool:
        """Verify links, record order, contents, count, and anchored head."""
        previous_hash = self.GENESIS_HASH
        if len(self._records) != self._entry_count:
            raise TamperDetected("An entry was added or removed from the chain")

        for expected_index, record in enumerate(self._records):
            try:
                if record["index"] != expected_index:
                    raise TamperDetected("Entry order or index was changed")
                if record["previous_hash"] != previous_hash:
                    raise TamperDetected("Previous-hash link was changed")
                expected_hash = self._digest(
                    expected_index, record["entry"], previous_hash
                )
                if record["hash"] != expected_hash:
                    raise TamperDetected("Entry contents or hash was changed")
                previous_hash = expected_hash
            except (KeyError, TypeError, ValueError) as exc:
                if isinstance(exc, TamperDetected):
                    raise
                raise TamperDetected("Stored record is malformed") from exc

        if previous_hash != self._head_hash:
            raise TamperDetected("The chain's final entry was removed or altered")
        return True

    def get_entries(self) -> List[Dict[str, Any]]:
        """Return defensive copies of entries in their original append order."""
        self.verify()
        return [copy.deepcopy(record["entry"]) for record in self._records]

    def __len__(self) -> int:
        return self._entry_count

@property
    def head_hash(self) -> str:
        """Return the current chain head digest."""
        return self._head_hash
