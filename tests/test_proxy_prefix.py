import json
import unittest
from unittest.mock import patch


class _Cursor:
    def __init__(self):
        self.query = ''

    def execute(self, query, *args):
        self.query = query

    def fetchone(self):
        if 'SELECT COUNT(*) FROM supplier' in self.query:
            return (1,)
        if 'SELECT * FROM customer WHERE is_admin = TRUE' in self.query:
            return {'customer_id': 1}
        return None

    def close(self):
        pass


class _Connection:
    def cursor(self, **kwargs):
        return _Cursor()

    def commit(self):
        pass

    def close(self):
        pass


with (
    patch('mysql.connector.connect', return_value=_Connection()),
    patch('time.sleep'),
    patch('builtins.print'),
):
    import back


class ProxyPrefixTests(unittest.TestCase):
    def setUp(self):
        self.client = back.app.test_client()

    def assert_index_urls(self, prefix=''):
        response = self.client.get(
            '/',
            headers={'X-Forwarded-Prefix': prefix} if prefix else {},
        )
        self.assertEqual(response.status_code, 200)
        html = response.get_data(as_text=True)

        for variable, endpoint in (
            ('loginUrl', 'login'),
            ('signupUrl', 'signup'),
            ('checkSessionUrl', 'check_session'),
            ('adminDashboardUrl', 'admin_dashboard'),
            ('customerDashboardUrl', 'customer_dashboard'),
        ):
            expected_url = f'{prefix}/{endpoint}' if prefix else f'/{endpoint}'
            self.assertIn(
                f'const {variable} = {json.dumps(expected_url)};',
                html,
            )

    def test_root_deployment_generates_root_urls_and_redirects(self):
        self.assert_index_urls()
        response = self.client.get('/cart')
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.headers['Location'], '/')

    def test_prefixed_deployment_generates_prefixed_urls_and_redirects(self):
        prefix = '/sandbox/test-deployment'
        self.assert_index_urls(prefix)
        response = self.client.get(
            '/cart',
            headers={'X-Forwarded-Prefix': prefix},
        )
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.headers['Location'], f'{prefix}/')

    def test_session_endpoint_reports_session_without_database_access(self):
        with self.client.session_transaction() as flask_session:
            flask_session['customer_id'] = 7
            flask_session['is_admin'] = True

        response = self.client.get(
            '/check_session',
            headers={'X-Forwarded-Prefix': '/sandbox/test-deployment'},
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json(), {'logged_in': True, 'is_admin': True})

    def test_page_templates_generate_prefix_aware_urls(self):
        prefix = '/sandbox/test-deployment'
        supplier = {'supplier_id': 'SUP001', 'name': 'Supplier', 'contact': '123'}
        medicine = {
            'medicine_id': 'MED001',
            'name': 'Medicine',
            'price': 10,
            'supplier_name': 'Supplier',
        }

        templates = (
            (
                'customer_dashboard.html',
                {'suppliers': [supplier]},
                '/test_medicines?supplier_id=SUP001',
            ),
            ('admin_dashboard.html', {}, '/medicines'),
            ('cart.html', {'cart_items': [], 'subtotal': 0}, '/update_cart_item'),
            ('buy.html', {'cart_items': [], 'order_total': 0}, '/confirm_order'),
            (
                'medicines.html',
                {'medicines': [], 'supplier_name': 'Supplier'},
                '/buy_single/__medicine_id__',
            ),
            (
                'buy_single.html',
                {'medicine': medicine, 'quantity': 1, 'order_total': 10},
                '/confirm_single_order',
            ),
            ('navbar.html', {}, '/api/cart/count'),
        )

        with back.app.test_request_context(
            '/',
            environ_overrides={'SCRIPT_NAME': prefix},
        ):
            for template, context, expected_path in templates:
                with self.subTest(template=template):
                    html = back.render_template(template, **context)
                    self.assertIn(prefix + expected_path, html)


if __name__ == '__main__':
    unittest.main()
