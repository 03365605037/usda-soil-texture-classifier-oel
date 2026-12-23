import unittest

from soil_classifier import classify_soil


class ClassifySoilTests(unittest.TestCase):
    def test_representative_texture_classes(self):
        samples = [
            ((90, 5, 5), "Sand"),
            ((80, 15, 5), "Loamy sand"),
            ((40, 40, 20), "Loam"),
            ((20, 20, 60), "Clay"),
            ((10, 85, 5), "Silt"),
            ((60, 30, 10), "Sandy loam"),
            ((55, 25, 20), "Sandy clay loam"),
            ((45, 49, 6), "Sandy loam"),
            ((10, 50, 40), "Silty clay"),
            ((50, 10, 40), "Sandy clay"),
            ((50, 15, 35), "Sandy clay"),
            ((30, 35, 35), "Clay loam"),
            ((10, 55, 35), "Silty clay loam"),
            ((55, 25, 20), "Sandy clay loam"),
            ((20, 65, 15), "Silt loam"),
        ]
        for components, expected in samples:
            with self.subTest(components=components):
                self.assertEqual(classify_soil(*components), expected)

    def test_rejects_components_outside_percentage_range(self):
        with self.assertRaisesRegex(ValueError, "between 0 and 100"):
            classify_soil(101, -1, 0)

    def test_rejects_percentages_that_do_not_sum_to_100(self):
        with self.assertRaisesRegex(ValueError, "add up to 100"):
            classify_soil(40, 40, 19)

    def test_allows_small_rounding_difference(self):
        self.assertEqual(classify_soil(40, 40, 20.005), "Loam")


if __name__ == "__main__":
    unittest.main()
