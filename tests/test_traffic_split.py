"""Tests for Traffic's independent dataset split and evaluation flow."""
import importlib.util
import pathlib
import unittest
from unittest.mock import Mock

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "traffic_split_under_test", ROOT / "9-traffic" / "traffic.py"
)
traffic = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(traffic)


class TrafficSplitTests(unittest.TestCase):
    def make_data(self, samples_per_class=10):
        labels = [label for label in range(3)
                  for _ in range(samples_per_class)]
        images = [np.full((30, 30, 3), index, dtype=np.uint8)
                  for index in range(len(labels))]
        return images, labels

    def test_three_splits_are_disjoint_and_cover_all_samples(self):
        images, labels = self.make_data()
        train, validation, test = traffic.split_dataset(images, labels)
        train_ids = set(train[0][:, 0, 0, 0].tolist())
        validation_ids = set(validation[0][:, 0, 0, 0].tolist())
        test_ids = set(test[0][:, 0, 0, 0].tolist())

        self.assertFalse(train_ids & validation_ids)
        self.assertFalse(train_ids & test_ids)
        self.assertFalse(validation_ids & test_ids)
        self.assertEqual(
            len(train_ids | validation_ids | test_ids), len(images)
        )

    def test_split_is_reproducible(self):
        images, labels = self.make_data()
        first = traffic.split_dataset(images, labels, seed=123)
        second = traffic.split_dataset(images, labels, seed=123)
        for left, right in zip(first, second):
            np.testing.assert_array_equal(left[0], right[0])
            np.testing.assert_array_equal(left[1], right[1])

    def test_each_sufficient_class_is_in_all_splits(self):
        images, labels = self.make_data(samples_per_class=5)
        splits = traffic.split_dataset(images, labels)
        for _, split_labels in splits:
            self.assertEqual(set(split_labels.tolist()), {0, 1, 2})

    def test_rare_class_is_kept_in_training_only(self):
        labels = [0] * 6 + [1] * 2
        images = [np.zeros((30, 30, 3), dtype=np.uint8)
                  for _ in labels]
        train, validation, test = traffic.split_dataset(images, labels)
        self.assertIn(1, set(train[1].tolist()))
        self.assertNotIn(1, set(validation[1].tolist()))
        self.assertNotIn(1, set(test[1].tolist()))

    def test_insufficient_data_fails_clearly(self):
        images = [np.zeros((30, 30, 3), dtype=np.uint8)] * 2
        with self.assertRaisesRegex(ValueError, "At least three"):
            traffic.split_dataset(images, [0, 1])

    def test_test_set_is_not_used_as_fit_validation_data(self):
        training = (np.zeros((4, 30, 30, 3)), np.zeros(4))
        validation = (np.ones((2, 30, 30, 3)), np.ones(2))
        test = (np.full((3, 30, 30, 3), 2), np.full(3, 2))
        model = Mock()
        model.evaluate.return_value = [0.25, 0.9]

        result = traffic.train_and_evaluate(
            model, training, validation, test, epochs=1
        )

        kwargs = model.fit.call_args.kwargs
        np.testing.assert_array_equal(kwargs["validation_data"][0], validation[0])
        np.testing.assert_array_equal(kwargs["validation_data"][1], validation[1])
        self.assertFalse(np.array_equal(kwargs["validation_data"][0], test[0]))
        model.evaluate.assert_called_once()
        np.testing.assert_array_equal(
            model.evaluate.call_args.args[0], test[0]
        )
        np.testing.assert_array_equal(
            model.evaluate.call_args.args[1], test[1]
        )
        self.assertEqual(result, [0.25, 0.9])


if __name__ == "__main__":
    unittest.main()
