import unittest
from unittest.mock import patch
if __package__:
    from . import app as basket
else:
    import app as basket

class BasketStatsTest(unittest.TestCase):
    def test_corrections_only_remove_matching_shots(self):
        with patch.object(basket, 'load_data', return_value=[]), patch.object(basket, 'save_data') as save:
            client = basket.app.test_client()
            client.post('/api/players', json=dict(name='Test', number='07', team='A'))
            players = save.call_args.args[0]
        with patch.object(basket, 'load_data', return_value=players), patch.object(basket, 'save_data'):
            def change(field, delta):
                response = client.post('/api/update', json=dict(id=1, field=field, delta=delta))
                self.assertEqual(response.status_code, 200)
            change('tpm', 1)
            change('twopm', -1)
            change('tpa', -1)
            self.assertEqual([players[0][k] for k in ('fgm','fga','tpm','tpa')], [1,1,1,1])
            change('tpm', -1)
            self.assertEqual([players[0][k] for k in ('fgm','fga','tpm','tpa')], [0,0,0,0])

if __name__ == '__main__':
    unittest.main()
