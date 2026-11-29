import copy
import unittest

from src.hash_chained_store import HashChainedStore, TamperDetected


class HashChainedStoreTests(unittest.TestCase):
    def setUp(self):
        self.entries = [
            {"id": 1, "date": "2031-03-14", "text": "First entry", "tags": ["family"]},
            {"id": 2, "date": "2031-06-02", "text": "Second entry", "tags": ["business"]},
            {"id": 3, "date": "2031-09-21", "text": "Third entry", "tags": ["family"]},
        ]
        self.store = HashChainedStore(self.entries)

    def test_valid_chain_verifies(self):
        self.assertTrue(self.store.verify())
        self.assertEqual(self.store.get_entries(), self.entries)

    def test_append_links_to_previous_hash(self):
        previous_head = self.store.head_hash
        self.store.append({"id": 4, "text": "Fourth entry"})
        self.assertEqual(self.store._records[-1]["previous_hash"], previous_head)
        self.assertTrue(self.store.verify())

    def test_appending_does_not_mutate_input(self):
        entry = {"id": 4, "tags": ["personal"]}
        original = copy.deepcopy(entry)
        self.store.append(entry)
        self.assertEqual(entry, original)

    def test_returned_entries_are_defensive_copies(self):
        returned = self.store.get_entries()
        returned[0]["text"] = "Changed outside the store"
        self.assertTrue(self.store.verify())
        self.assertEqual(self.store.get_entries()[0]["text"], "First entry")

    def test_modified_entry_is_detected(self):
        self.store._records[1]["entry"]["text"] = "Modified"
        with self.assertRaises(TamperDetected):
            self.store.verify()

    def test_deleted_entry_is_detected(self):
        self.store._records.pop(1)
        with self.assertRaises(TamperDetected):
            self.store.verify()

    def test_deleted_last_entry_is_detected(self):
        self.store._records.pop()
        with self.assertRaises(TamperDetected):
            self.store.verify()

    def test_reordered_entries_are_detected(self):
        self.store._records[0], self.store._records[1] = (
            self.store._records[1], self.store._records[0]
        )
        with self.assertRaises(TamperDetected):
            self.store.verify()

    def test_non_json_entry_is_rejected_without_append(self):
        before = len(self.store)
        with self.assertRaises(ValueError):
            self.store.append({"not_json": object()})
        self.assertEqual(len(self.store), before)
        self.assertTrue(self.store.verify())


if __name__ == "__main__":
    unittest.main()
