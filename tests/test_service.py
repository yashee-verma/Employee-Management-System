import unittest
from unittest.mock import patch
from decimal import Decimal
import employee_service as s

class ServiceTests(unittest.TestCase):
    @patch('employee_service.execute')
    def test_add(self, execute):
        s.add_employee('Asha','ASHA@example.com','IT','Developer','600000')
        self.assertEqual(execute.call_args.args[1],('Asha','asha@example.com','IT','Developer',Decimal('600000')))
    @patch('employee_service.execute')
    def test_invalid_email(self, execute):
        with self.assertRaises(ValueError): s.add_employee('Asha','bad','IT','Developer','1')
        execute.assert_not_called()
    @patch('employee_service.execute',return_value=1)
    def test_promote(self, execute):
        s.promote_employee(1,'Senior Developer','50000')
        self.assertEqual(execute.call_args.args[1],('Senior Developer',Decimal('50000'),1))
    @patch('employee_service.execute',return_value=0)
    def test_missing_remove(self, execute):
        with self.assertRaises(ValueError): s.remove_employee(1)
    def test_invalid_money(self):
        for value in ['NaN','Infinity','-1','1.001','abc']:
            with self.subTest(value=value), self.assertRaises(ValueError): s.money(value)
    @patch('employee_service.execute',return_value=[])
    def test_display(self, execute):
        self.assertEqual(s.display_employees('IT'),[])
        self.assertEqual(execute.call_args.args[1],('%IT%',)*4)
