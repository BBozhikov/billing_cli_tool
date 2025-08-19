import unittest
from unittest.mock import patch, MagicMock
from billing_refactor_me.billing.discount_service import DiscountService

class TestDiscountService(unittest.TestCase):

    def setUp(self):
        DiscountService._reset_singleton()
        # self.service1 = DiscountService()

        # engine_mock = MagicMock()
        # connection_mock = MagicMock()

        # connection_mock.execute.return_value = [
        #     ("VIP", 20),    # 20% -> 0.2
        #     ("LOYAL", 10),  # 10% -> 0.1
        #     ("DEFAULT", 5)  # 5%  -> 0.05
        # ]

        # engine_mock.connect.return_value.__enter__.return_value = connection_mock
        # patcher = patch(
        #     "billing_refactor_me.billing.discount_service.create_engine",
        #     return_value=engine_mock
        # )
        # self.addCleanup(patcher.stop)
        # self.mock_create_engine = patcher.start()

        patcher = patch("billing_refactor_me.billing.discount_service.DatabaseIO")
        self.MockDatabaseIO = patcher.start()
        self.addCleanup(patcher.stop)

        self.MockDatabaseIO.get_discounts_information.side_effect = (
        lambda: {"VIP": 0.2, "LOYAL": 0.1, "DEFAULT": 0.05}
        )

        self.MockDatabaseIO.insert_discount_into_database.return_value = None

        self.service1 = DiscountService()

    def test_singleton(self):
        service2 = DiscountService()

        self.assertIs(self.service1, service2)

    def test_init_instance_for_correct_initialization_with_deafaults(self):
        expected = {            
            "VIP": 0.2,
            "LOYAL": 0.1,
            "DEFAULT": 0.05
        }
        real = self.service1._client_discounts

        self.assertEqual(expected, real)

    def test_get_discount_for_loyal(self):
        expected = 0.1
        real = self.service1.get_discount("LOYAL")

        self.assertEqual(expected, real)

    def test_get_discount_for_default(self):
        expected = 0.05
        real = self.service1.get_discount()

        self.assertEqual(expected, real)


    def test_add_discount_wrong_range(self):

        with self.assertRaises(ValueError):
            self.service1.add_discount("LOCAL", 2)
    
    def test_add_discount_by_chabging_value_of_already_created_key(self):
        expected = 0.3
        self.service1.add_discount("VIP", 0.3)
        real = self.service1.get_discount("VIP")

        self.assertEqual(expected, real)

    def test_reset_discounts(self):
        initial_state = self.service1._client_discounts
        self.service1.add_discount("LOCAL", 0.5)
        self.service1.add_discount("VIP", 0.3)

        self.service1.reset_discounts()
        final_state = self.service1._client_discounts

        self.assertEqual(initial_state, final_state)

    def test_add_discount_in_correct_range(self):
        self.service1.add_discount("LOCAL", 0.5)
        self.assertIn('LOCAL', self.service1._client_discounts)

    def test_reset_singleton_creates_new_instance(self):
        self.service1.add_discount("LOCAL", 0.5)

        first_dict = self.service1._client_discounts
        DiscountService._reset_singleton()
        new_service = DiscountService()
        second_dict = new_service._client_discounts

        self.assertIsNot(first_dict, second_dict)      # different dict objects
        self.assertNotIn("LOCAL", second_dict)