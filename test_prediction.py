import unittest
from data_processing import load_sales_data, load_preorders_data
from demand_prediction import predict_demand, predict_all_dishes


def record(sales=40, sold_out=False, unmet_evidence=False,
           unmet_demand=None, alpha=0.15, weight=1):
    return dict(sales=sales, sold_out=sold_out, unmet_evidence=unmet_evidence,
                unmet_demand=unmet_demand, alpha=alpha, weight=weight)


class PredictionTests(unittest.TestCase):
    def test_normal(self):
        self.assertEqual(predict_demand([record()]), 40)

    def test_unknown_unmet(self):
        self.assertEqual(predict_demand([record(sold_out=True, unmet_evidence=True)]), 46)

    def test_known_unmet(self):
        self.assertEqual(predict_demand([record(sold_out=True, unmet_evidence=True, unmet_demand=8)]), 48)

    def test_no_evidence(self):
        self.assertEqual(predict_demand([record(sold_out=True)]), 40)

    def test_event(self):
        self.assertEqual(predict_demand([record()], True), 48)

    def test_weighted_average(self):
        self.assertEqual(predict_demand([record(40, weight=0.5), record(38, weight=0.3), record(35, weight=0.2)]), 39)

    def test_zero_weights(self):
        with self.assertRaises(ValueError):
            predict_demand([record(weight=0)])

    def test_empty(self):
        with self.assertRaises(ValueError):
            predict_demand([])

    def test_invalid_sales(self):
        with self.assertRaises(ValueError):
            predict_demand([record(-1)])

    def test_missing_alpha(self):
        with self.assertRaises(ValueError):
            predict_demand([record(sold_out=True, unmet_evidence=True, alpha=None)])

    def test_nonfinite_beta(self):
        with self.assertRaises(ValueError):
            predict_demand([record()], True, float('nan'))

    def test_sample_integration(self):
        data = load_sales_data()
        result = predict_all_dishes(data['chicken_rice'], data['chicken_noodle_soup'], True)
        self.assertEqual(result, {'est_rice_demand': 50, 'est_noodle_demand': 28})
        self.assertTrue(all(type(v) is int for v in result.values()))

    def test_preorders(self):
        rows = load_preorders_data()
        self.assertEqual(len(rows), 4)
        self.assertTrue(all(r['switch_status'] == 'pending' for r in rows))


if __name__ == '__main__':
    unittest.main()
